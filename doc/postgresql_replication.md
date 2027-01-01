# PostgreSQL High Availability & Replication (Pgpool-II)

Migasfree Swarm implements a robust **High Availability (HA)** architecture using **Pgpool-II** as a gateway and **PostgreSQL Streaming Replication** for data consistency.

## Architecture

The system consists of a `database` service running in `global` mode, a `pgpool` service acting as the intelligent read/write gateway, and a `pgbouncer` service placed in front of `pgpool` for high-concurrency application traffic.

### 1. PgBouncer (Transaction Pooler)

`core`, `worker`, and `beat` connect to `pgbouncer` (deployed automatically when `POSTGRES_HOST='pgpool'`). Operating in `transaction` mode, PgBouncer absorbs short-lived TCP/SCRAM connection churn from Django (`CONN_MAX_AGE=0`) and multiplexes it over a bounded pool of persistent connections to `pgpool`, keeping Pgpool-II slots and CPU free.

* Services that stay directly on `pgpool`: `manager` (runs `SHOW pool_nodes`, `SHOW pool_backend_stats`, `SHOW pool_pools`), `database_console` (interactive pgAdmin sessions), `mcp-server`, and `tda` (low traffic, read-only `mcp_ro` user).
* Compatibility: Django uses `DISABLE_SERVER_SIDE_CURSORS = True` by default when `POSTGRES_HOST == "pgbouncer"` so `.iterator()` queries work safely under transaction pooling.

### 2. Pgpool-II (The Gateway)

Pgpool-II routes traffic to the PostgreSQL cluster and provides:

- **Load Balancing**: Distributes read-only queries across all available Replicas in multi-node clusters. Automatically sets `load_balance_mode = off` on single-node deployments (overridable via `PGPOOL_LOAD_BALANCE_MODE`).
- **Accept Serialization**: Runs with `serialize_accept = on` by default (`PGPOOL_SERIALIZE_ACCEPT`) to reduce child-process wakeup contention.
- **Failover Management**: Automatically detects a Primary failure and promotes a new main node (or stops writes to protect data).
- **Auto-Failback**: Automatically re-integrates recovered database nodes into the cluster without manual intervention.
- **Connection Caching**: Keeps backend connections warm between PostgreSQL and Pgpool-II.

### 3. PostgreSQL (The Storage)

Deployed as a `global` service, meaning every eligible node runs a database instance.

- **Primary Node**: The source of truth. Designated via `PRIMARY_IP`.
- **Standby Nodes (Replicas)**: Synchronize in real-time using Streaming Replication from the Primary.

```mermaid
graph TD
    App["core / worker / beat"] --> PgBouncer["PgBouncer (transaction pool)"]
    PgBouncer --> Pgpool["Pgpool-II Gateway"]
    Direct["manager / database_console / mcp-server / tda"] --> Pgpool
    Pgpool -- "Writes & Reads" --> Primary["PostgreSQL PRIMARY"]
    Pgpool -- "Load Balanced Reads" --> Replica1["PostgreSQL REPLICA"]
    Pgpool -- "Load Balanced Reads" --> ReplicaN["PostgreSQL REPLICA"]
    Primary -. "Streaming WAL" .-> Replica1
    Primary -. "Streaming WAL" .-> ReplicaN
```

> [!NOTE]
> Multi-node read-splitting and failover remain fully active because `pgbouncer` forwards traffic through `pgpool` (where `load_balance_mode = on` whenever `node_count > 1`). Keep `max_connections` aligned across all PostgreSQL nodes, as Pgpool-II auto-sizes `num_init_children` from the minimum reachable value.

> [!WARNING]
> **Operational tuning notes:**
>
> * **Do not set `POSTGRES_CONN_MAX_AGE > 0` directly against `pgpool`**: Pgpool-II uses session-level pooling; persistent connections from `core` ASGI threads can hold `Idle` slots until `client_idle_limit`, starving `manager` health checks (`SELECT 1`). Keep `POSTGRES_CONN_MAX_AGE=0` (default).
> * **Existing stacks upgrading to `pgbouncer`**: `build/core/defaults/default_settings.py` is only copied when `/mnt/datashare/conf/settings.py` does not exist. Add `"DISABLE_SERVER_SIDE_CURSORS": os.environ.get("POSTGRES_HOST") == "pgbouncer"` manually to existing `settings.py` files before relying on `.iterator()` queries under transaction pooling.

## Configuration

The cluster is defined by static IPs to ensure stability within the Swarm overlay network.

| Variable | Description |
| :--- | :--- |
| `PRIMARY_IP` | The static IP of the node acting as the master database. |
| `REPLICAS_IP` | Comma-separated list of static IPs for standby nodes. |

> **IMPORTANT**: For Pgpool-II to reach the database nodes via these static IPs, the `database` service MUST publish its port in **host mode**. The variable that configures this port is `PORT_DATABASE`. Without this being correctly set, Pgpool will be unable to connect and will remain in a wait loop.
>
> **SECURITY WARNING**: Exposing `PORT_DATABASE` on the host makes the database accessible to anyone with network access to the node. **DO NOT expose this port to the public internet**. Use a firewall (iptables/ufw) to restrict access solely to the IPs of the cluster nodes or connect via a secure VPN.

### Startup Logic

- **Wait-for-Primary**: Pgpool-II will not start until the `PRIMARY_IP` is reachable on port 5432. This prevents "blind" starts where the gateway is up but has nowhere to send writes.
- **Permissive Replicas**: Standby nodes are checked at startup. If they are down, Pgpool-II will still start (provided the Primary is UP) and wait for the Auto-Attach logic to pick them up later.

## Failover & Recovery Strategy

In Migasfree Swarm, database failover is handled following **Infrastructure as Code** principles. If the Primary node fails, the recovery process is declarative and safe.

### 1. Handling Primary Failure

When the Primary node becomes unavailable:

1. **Identify a new Primary**: Choose one of your healthy Standby (Replica) nodes to become the new boss.
2. **Update Configuration**: Edit your `stack.conf` file and update the `POSTGRES_PRIMARY_NODE` variable with the hostname of the chosen node.

    ```python
    POSTGRES_PRIMARY_NODE = 'worker-node-02'
    ```

3. **Redeploy**: Run the deployment command from the Manager node:

    ```bash
    migasfree-swarm deploy
    ```

### 2. The Auto-Promotion Process

When you redeploy with a new `POSTGRES_PRIMARY_NODE`, the following happens automatically:

- The database container on the designated node detects it should now be the Primary.
- It finds an existing `standby.signal` file (indicating it was previously a replica).
- It automatically executes `pg_ctl promote`, removes the standby signal, and opens for writes.
- The gateway (Pgpool-II or HAProxy) detects the new primary and resumes traffic.

### 3. Re-integrating the Old Primary

When the failed node comes back online:

- It will start as a **Replica** (because the `stack.conf` now says so).
- The entrypoint will detect that its local data is "dirty" (it was a primary before).
- For safety and consistency, it will **wipe its local data** and perform a fresh `pg_basebackup` from the current Primary.
- It joins the cluster as a healthy, synchronized Standby.

> **Note**: Manual promotion via `pg_ctl promote` is discouraged as it can lead to "Split-Brain" scenarios. Always use the `stack.conf` update and redeploy flow to ensure the cluster state matches your configuration.

## Automatic Recovery (Auto-Attach)

Migasfree Swarm includes a lightweight **Auto-Attach** background process within the Pgpool container:

1. It monitors the status of all configured backends every 15 seconds.
2. If a node is marked as `DOWN` in Pgpool but its port `5432` is reachable, the process automatically triggers a `pcp_attach_node` command.
3. This allows nodes to join the cluster automatically after a reboot, network flicker, or maintenance, achieving a "self-healing" state.

## Failover Operations

### Automatic Failback

With `auto_failback = on`, when a previously failed node comes back online, it is automatically re-attached as a standby.

### Manual Node Management

If manual intervention is required, use the `PCP` (Pgpool Control Protocol) tools via the container:

```bash
# Check node status
docker exec -it <pgpool_cid> pcp_node_info -h localhost -U migasfree -w

# Manually attach a node
docker exec -it <pgpool_cid> pcp_attach_node -h localhost -U migasfree -w <node_id>
```

## Security

- **Authentication**: Pgpool-II uses `pool_hba.conf` and `pool_passwd` (SCRAM-SHA-256) to secure connections.
- **Internal Traffic**: All replication and health-check traffic remains within the internal Swarm overlay network.
- **Secrets Management**: Database and PCP credentials are managed via Docker Secrets (`<stack>_superadmin_pass`).
