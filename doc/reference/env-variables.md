# Configuration Variables

This document provides a comprehensive reference of all configuration variables.

> [!NOTE]
> There are two levels of configuration files:
>
> 1. **Cluster level** (`/etc/migasfree-swarm/cluster.conf`): Configuration for storage and shared infrastructure.
> 2. **Stack level** (`/mnt/cluster/datashares/<stack_name>/stack.conf`): Configuration specific to each deployed stack.

---

## 🏗️ Cluster Configuration Variables

These variables are defined during the cluster initialization and affect the entire infrastructure.

| Variable | Description | Default |
| :--- | :--- | :--- |
| `DATASHARE_FS` | Volume type: `local` (single node) or `nfs` (multi-node). | `local` |
| `DATASHARE_SERVER` | IP address or FQDN of the NFS server (Required if `DATASHARE_FS=nfs`). | `x.x.x.x` |
| `DATASHARE_PATH` | Exported path on the NFS server. | `/exports/migasfree-swarm` |
| `DATASHARE_PORT` | Port for the NFS service. | `2049` |

---

## 🚀 Stack Configuration Variables

These variables customize the behavior of a specific Migasfree stack.

### 🌐 General & Networking

| Variable | Description | Default |
| :--- | :--- | :--- |
| `FQDN` | Fully Qualified Domain Name for the stack access. | `migasfree.acme.com` |
| `TZ` | System time zone for all containers. | `Europe/Madrid` |
| `PORT_HTTP` | Port where the cluster serves HTTP traffic. | `80` |
| `PORT_HTTPS` | Port where the cluster serves HTTPS traffic. | `443` |
| `NETWORK_MNG` | Networks/hosts allowed to access administrative consoles. Space-separated List. | `127.0.0.1` |
| `NETWORK_MCP` | Networks/hosts allowed to access the MCP server (Model Context Protocol). | `127.0.0.1` |
| `RATE_LIMIT` | Max request rate per 10s tracked by `base32+src` (`len 20`) to prevent DDoS while avoiding URL hash collisions. | `600` |

### 🔒 SSL/TLS & Authentication

| Variable | Description | Options |
| :--- | :--- | :--- |
| `HTTPSMODE` | Certificate generation mode. | `manual` (self-signed) / `auto` (Let's Encrypt) |
| `MTLS` | Enforce Mutual TLS (client certificates) for console access. | `True` / `False` |

### 📁 Database (PostgreSQL)

| Variable | Description | Default |
| :--- | :--- | :--- |
| `POSTGRES_HOST` | Database host. Use `pgpool` for HA (`database` + `pgpool` + `pgbouncer`), `database` for direct, or an IP/FQDN for external. | `pgpool` |
| `POSTGRES_PORT` | Internal port for PostgreSQL/Pgpool/PgBouncer. | `5432` |
| `PORT_DATABASE` | Port to publish PostgreSQL instances on the host nodes (dangerous if public). | `5432` |
| `POSTGRES_DB` | Name of the database. | `migasfree` |
| `POSTGRES_USER` | Primary database user. | `migasfree` |
| `REPLICATION_USER` | User for PostgreSQL streaming replication. | `repuser` |
| `MCP_RO_USER` | Read-only user for MCP tool access. | `mcp_ro` |
| `POSTGRES_PRIMARY_NODE` | Hostname of the Swarm node acting as Primary for replication. | `node-1` |
| `POSTGRESQL_CONF` | Pipe-separated list of custom PG settings (e.g. `work_mem=32MB\|max_connections=100`). When `max_connections` is omitted, the primary auto-sizes it to `clamp(nproc * 15, 100, 300)` and replicas sync from the primary. | `work_mem=32MB` |
| `POSTGRES_CONN_MAX_AGE` | Django persistent DB connection lifetime in seconds for `core`/`worker`/`beat` (`default_settings.py`, runtime env var). Keep `0` when using Pgpool-II or PgBouncer. | `0` |
| `POSTGRES_CONN_HEALTH_CHECKS` | Enable Django connection health checks before reusing persistent connections (runtime env var). | `False` |
| `POSTGRES_DISABLE_SERVER_SIDE_CURSORS` | Disable Django server-side cursors (needed for `.iterator()` under PgBouncer transaction pooling). Defaults to `True` when `POSTGRES_HOST == "pgbouncer"`. | auto (`True` on `pgbouncer`) |
| `PGPOOL_MAX_POOL` | Cached backend connections per `(user, database)` pair in each Pgpool-II child process (runtime container env var). | `2` |
| `PGPOOL_NUM_INIT_CHILDREN` | Override Pgpool-II child process count. When unset, auto-sizes to `clamp((min_max_connections - 12) / PGPOOL_MAX_POOL, 16, 144)` across reachable backends (fallback assumes `max_connections=100`). | auto-sized |
| `PGPOOL_CLIENT_IDLE_LIMIT` | Seconds before Pgpool-II drops an idle client connection, reclaiming leaked/orphaned sockets without closing cached backend connections. | `120` |
| `PGPOOL_SERIALIZE_ACCEPT` | Serialize `accept()` across Pgpool-II child processes to reduce thundering-herd wakeups (runtime container env var). | `on` |
| `PGPOOL_LOAD_BALANCE_MODE` | Override Pgpool-II read load balancing. When unset, auto-sets to `off` for single-node clusters and `on` for multi-node clusters. | auto (`off` / `on`) |
| `PGBOUNCER_POOL_MODE` | PgBouncer pooling mode (`transaction`, `session`, or `statement`). | `transaction` |
| `PGBOUNCER_DEFAULT_POOL_SIZE` | Default server connections per `(user, database)` pair maintained by PgBouncer toward Pgpool-II. | `60` |
| `PGBOUNCER_MAX_DB_CONNECTIONS` | Hard cap on server connections opened by PgBouncer to each backend database. | `100` |
| `PGBOUNCER_BACKEND_HOST` | Upstream host for PgBouncer (runtime container env var). | `pgpool` |
| `PGBOUNCER_BACKEND_PORT` | Upstream port for PgBouncer (runtime container env var). | `POSTGRES_PORT` (`5432`) |
| `PGBOUNCER_AUTH_TYPE` | Client authentication method used by PgBouncer (runtime container env var). | `scram-sha-256` |
| `PGBOUNCER_MAX_CLIENT_CONN` | Maximum concurrent client connections accepted by PgBouncer (runtime container env var). | `2000` |
| `PGBOUNCER_MIN_POOL_SIZE` | Minimum warm server connections kept in the PgBouncer pool (runtime container env var). | `10` |
| `PGBOUNCER_RESERVE_POOL_SIZE` | Extra reserve server connections available during traffic spikes (runtime container env var). | `20` |
| `PGBOUNCER_RESERVE_POOL_TIMEOUT` | Seconds a client waits before PgBouncer allocates a reserve connection (runtime container env var). | `2` |
| `PGBOUNCER_SERVER_IDLE_TIMEOUT` | Seconds before an unused PgBouncer backend connection is closed (runtime container env var). | `300` |
| `PGBOUNCER_SERVER_LIFETIME` | Maximum lifetime (seconds) of a PgBouncer backend connection (runtime container env var). | `3600` |
| `PGBOUNCER_CLIENT_IDLE_TIMEOUT` | Seconds before an idle PgBouncer client connection is disconnected (runtime container env var). | `120` |

> [!IMPORTANT]
> In existing stacks, `build/core/defaults/default_settings.py` is only copied if `/mnt/datashare/conf/settings.py` does not already exist. Add `DISABLE_SERVER_SIDE_CURSORS` manually to existing `settings.py` files when switching `core`/`worker`/`beat` to `pgbouncer`.

### 🧠 Datastore (Redis)

| Variable | Description | Default |
| :--- | :--- | :--- |
| `REDIS_HOST` | Redis server host. Use `datastore` for the internal service. | `datastore` |
| `REDIS_PORT` | Port for the Redis service. | `6379` |
| `REDIS_DB` | Redis database index. | `0` |
| `REDIS_MAX_CONNECTIONS` | Max connections in the shared Redis `ConnectionPool` used by `manager` (runtime container env var). | `128` |

### ⚖️ Scalability (Replicas)

> [!NOTE]
> `core` and `database` run in Swarm `global` mode (one instance per node). Exclude a node with `node.labels.core=false` or `node.labels.database=false`.

| Variable | Description | Default |
| :--- | :--- | :--- |
| `REPLICAS_public` | Number of public-facing instances. | `1` |
| `REPLICAS_worker` | Number of background task worker instances. | `1` |
| `REPLICAS_tunnel` | Number of Multi-Protocol Tunnel Relay instances. | `1` |
| `REPLICAS_console` | Number of Migasfree administrative console instances. | `1` |
| `REPLICAS_database_console` | Availability of the DB admin console (set to `0` for production). | `1` |
| `REPLICAS_datastore_console` | Availability of the Redis admin console (set to `0` for production). | `1` |
| `REPLICAS_worker_console` | Availability of the Celery Flower console (set to `0` for production). | `1` |

### 🛠️ Advanced Features

| Variable | Description | Default |
| :--- | :--- | :--- |
| `PMS_ENABLED` | Comma-separated list of enabled Package Management Systems (apt, yum, pacman, apk, wpt). | `pms-apt,...` |
| `TUNNEL_CONNECTIONS` | Max concurrent connections for the Tunnel Relay (adjust ulimits accordingly). | `50000` |
| `BACKUP_CRON` | Crontab syntax for scheduling database backups. | `00 00 * * *` |
| `DEBUG` | Enable verbose (`DEBUG` level) logging for the manager and status services (`core` defaults to `INFO`). | `false` |

### 📉 Sync Optimization (Saturation Strategy)

| Variable | Description | Default |
| :--- | :--- | :--- |
| `SYNC_MAX_DB_LATENCY` | Threshold (seconds) to consider the database saturated. | `0.5` |
| `SYNC_MAX_CORE_LOAD` | Max CPU load (%) to consider core instances saturated. | `90` |
| `SYNC_MAX_CONCURRENCY` | Max concurrent sync processes from the queue. | `50` |
| `SYNC_QUEUE_PROCESS_INTERVAL` | Interval (seconds) to process the synchronization queue. | `30` |
| `METRICS_RECORDING_INTERVAL` | Interval (seconds) to record server performance metrics. | `15` |
| `METRICS_RETENTION_LIMIT` | Duration (seconds) to keep metrics history in memory. | `14400` |
