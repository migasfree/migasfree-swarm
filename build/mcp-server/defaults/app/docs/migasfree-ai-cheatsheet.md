# migasfree v5 — Semantic Technical Reference for AI Agents

> **Context**: Comprehensive, zero-redundancy technical specification of migasfree v5 (Architecture, Swarm Orchestration, Server & Client Configurations, REST API, MCP Integration, CLI Reference, and Troubleshooting).

---

## 1. System Architecture & Model

### 1.1 Conceptual Model

- **SCM Paradigm**: Software Configuration Management via native package management systems (PMS: apt, yum, pacman, apk, wpt) and declarative state convergence.
- **Client Triad**:
  - `migasfree-client`: Convergence engine, attribute evaluation, hardware/software inventory upload, scheduled via systemd timer (`OnBootSec=5min`, `OnUnitActiveSec=2h`, `RandomizedDelaySec=10min`).
  - `migasfree-agent`: Outbound resident service for encrypted TCP/WebSocket tunneling (SSH 22, VNC 5900, RDP 3389) with zero port-forwarding requirements and automatic mTLS certificate reuse.
  - `migasfree-play`: Graphical desktop self-service software catalog (Quasar/Vite) requiring no superuser privileges.
- **Server Topology (migasfree-swarm)**:
  - **Docker Swarm** multi-service orchestration with HAProxy edge load-balancer (HTTPS / mTLS), FastAPI (`core` + `manager`), Django backend, Celery workers (`worker`), Redis datastore (`datastore`), PostgreSQL (`database` with streaming replication) and Pgpool-II gateway.
  - **Datashare Storage**: Shared filesystem (`local` or `nfs` at `/exports/migasfree-swarm`).
- **Logical Configuration Entities**:
  - **Project**: Root container matching base OS distribution/flavour (e.g., `Debian-12`).
  - **Attribute**: Key/Value characteristic evaluated on client (Dynamic Formula via Python/Bash) or server (Static / Server-side tag).
  - **Deployment**: Package delivery policy (Internal / External / Application Catalog / Available / Migration).
  - **Singularity**: Computer ID (CID) override for granular rule targeting.

## 2. Server Configuration Reference (`cluster.conf`, `stack.conf`, `settings.py`)

> Order and simplification are the first steps toward the mastery of a subject.
> — Thomas Mann

The day-to-day stability of migasfree depends on how you tune every layer of its infrastructure. A production deployment never sits still: it will ask you to calibrate networking, load ceilings, access policies, the database, and backend constants as your organization grows.

In this reference guide you will walk through all configuration files for the server and `migasfree-swarm`, organized in three layers:

1. **The infrastructure and cluster layer** (`cluster.conf`).
2. **The service stack and deployment layer** (`stack.conf`).
3. **The backend layer** (`settings.py`).

While in Chapter 10 (Stack) you learned the purpose of each service, here you will find the details of each directive, its default value, and practical guidance for choosing the right values for your fleet profile.

### Cluster

The `cluster.conf` file defines the shared storage and data backend for the Docker Swarm cluster. It lives on the manager node and is consulted during deployment and infrastructure initialization.

- **Standard location on manager node**: `/etc/migasfree-swarm/cluster.conf`

#### Storage Directives

The migasfree infrastructure requires a shared storage space (*datashare*) hosting package repositories, stores, backups, and mTLS certificates.

| Variable           | Technical Description                                                                                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `DATASHARE_FS`     | Type of shared filesystem. Supported values: `local` (for single-node or lab environments) and `nfs` (for multi-node production clusters).  *(Default: `local`)*. |
| `DATASHARE_SERVER` | IP address or fully qualified domain name of the NFS server exporting shared volumes.  *(Mandatory when `DATASHARE_FS=nfs`)*.                                     |
| `DATASHARE_PATH`   | Absolute path exported on the NFS server where data for all stacks will reside.  *(Default: `/exports/migasfree-swarm`)*.                                         |
| `DATASHARE_PORT`   | TCP/UDP network port used for communication with the NFS service.  *(Default: `2049`)*.                                                                           |

#### Production Configuration Example

In a high-availability cluster with network storage, `cluster.conf` adopts the following structure:

```ini
# /etc/migasfree-swarm/cluster.conf
DATASHARE_FS='nfs'
DATASHARE_SERVER='192.168.10.50'
DATASHARE_PATH='/exports/migasfree-swarm'
DATASHARE_PORT='2049'
```

> **NOTE:** If `DATASHARE_FS='local'` is selected, migasfree-swarm will use local directories on the manager node (typically under `/var/lib/docker/volumes/`), which disables data container mobility across different compute nodes.

### Stack

Each service stack deployed in migasfree-swarm has its own `stack.conf`, which handles the operational behavior, networking, security, and container sizing of that instance.

- **Location in Datashare console**: `/stack.conf` (at the root of the stack volume).

> **TIP:** **Two classic first-cluster slip-ups**: leaving `NETWORK_MNG` wide open to the world on an exposed server—or forgetting to open `NETWORK_MCP` beyond `127.0.0.1` when connecting a remote assistant and hitting a `403`—and forgetting to set `*_console` replicas back to `0` in production, wasting memory for nothing.

Below are its directives grouped by operational domain:

#### Identity, Network, and General Access

These govern public identity and ingress ports of the HAProxy edge load balancer:

| Variable     | Description                                                                                                                                                                           |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `STACK`      | Identifying name of the stack. Assigned during initial deployment; do not modify manually.                                                                                            |
| `FQDN`       | Fully qualified domain name through which clients and administrators access the server.  *(Default: `migasfree.acme.com`)*.                                                     |
| `FQDN_IP`    | IP address automatically captured from the host’s `/etc/hosts` file. Useful in dev environments or networks without a DNS server. If empty, standard DNS resolution is used.          |
| `TZ`         | Time zone applied to all stack containers to synchronize timestamps.  *(Default: `Europe/Madrid`)*.                                                                             |
| `PORT_HTTP`  | Port on which the cluster listens for incoming HTTP requests.  *(Default: `80`)*.                                                                                               |
| `PORT_HTTPS` | Port on which the cluster listens for HTTPS requests.  *(Default: `443`)*.                                                                                                      |
| `RATE_LIMIT` | Maximum number of requests permitted within a 10-second window from the same IP and URL before returning an anti-DDoS HTTP 429 (*Too Many Requests*) code.  *(Default: `100`)*. |

#### Edge Security and Certificates

| Variable      | Description                                                                                                                                                                                                                                                                                                                                            |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `HTTPSMODE`   | TLS certificate issuance and management mode. Supported options: `manual` (custom or locally generated self-signed certificates) or `auto` (automatic issuance and renewal via Let’s Encrypt ACME HTTP-01 challenge).  *(Default: `manual`)*.                                                                                                    |
| `MTLS`        | When set to `True`, HAProxy requires mutual TLS authentication using X.509 certificates issued by the internal CA, both for each workstation’s **machine certificates** (`migasfree-client` and `migasfree-agent`) and for **administrator certificates** in the browser when accessing administrative consoles and APIs.  *(Default: `False`)*. |
| `NETWORK_MNG` | Space-separated list of IP addresses or CIDR networks authorized to access administrative consoles (Flower, pgAdmin, RedisInsight, HAProxy Stats).  *(Default: `0.0.0.0/0`)*.                                                                                                                                                                    |
| `NETWORK_MCP` | Addresses authorized to communicate with the MCP (*Model Context Protocol*) server.  *(Default: `127.0.0.1`)*.                                                                                                                                                                                                                                   |
| `MCP_RO_USER` | Read-only PostgreSQL user used by the MCP server and the `tda` service to query the database without write permissions.  *(Default: `mcp_ro`)*.                                                                                                                                                                                                  |

> **WARNING:** In production environments exposed to open networks, always restrict `NETWORK_MNG` to your corporate management subnets to prevent public exposure of consoles.

#### PostgreSQL Database and Replication

These directives control connections to the relational database engine and the Pgpool-II cluster:

| Variable                | Description                                                                                                                                                                                                                                                                                                   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `POSTGRES_HOST`         | Database engine connection mode. Internal options: `pgpool` (high-availability gateway with read/write splitting) or `database` (direct single-node connection). If an external IP or FQDN is provided, internal services are not deployed and the remote host is connected to.  *(Default: `pgpool`)*. |
| `POSTGRES_PORT`         | Internal communication port for PostgreSQL or Pgpool.  *(Default: `5432`)*.                                                                                                                                                                                                                             |
| `PORT_DATABASE`         | Port published in *host* mode on cluster nodes. Required when using Pgpool-II with static IPs so the gateway can reach database nodes across the Swarm cluster.  *(Default: `5432`)*.                                                                                                                   |
| `POSTGRES_DB`           | Name of the main application database.  *(Default: `migasfree`)*.                                                                                                                                                                                                                                       |
| `POSTGRES_USER`         | Owner user of the migasfree database.  *(Default: `migasfree`)*.                                                                                                                                                                                                                                        |
| `REPLICATION_USER`      | Technical user used for streaming physical replication connections.  *(Default: `repuser`)*.                                                                                                                                                                                                            |
| `POSTGRES_PRIMARY_NODE` | Name of the Swarm cluster node acting as primary write node for PostgreSQL.  *(Default: `node-1`)*.                                                                                                                                                                                                     |
| `POSTGRESQL_CONF`       | Pipe-separated list of configuration parameters injected into `postgresql.conf` (e.g., `work_mem=64MB|max_connections=100`).  *(Default: `work_mem=32MB`)*.                                                                                                                                             |

#### In-Memory Datastore (Redis)

| Variable     | Description                                                                                                                                                                   |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `REDIS_HOST` | Host of the Redis service. In standard setups, `datastore` is used; if using an external server outside the cluster, specify its IP or FQDN.  *(Default: `datastore`)*. |
| `REDIS_PORT` | Connection port to the Redis service.  *(Default: `6379`)*.                                                                                                             |
| `REDIS_DB`   | Logical database index within the Redis instance.  *(Default: `0`)*.                                                                                                    |

#### Scalability and Replica Sizing

Allows configuring the number of running instances for each stack microservice:

| Variable                     | Microservice Function                                                                                                                                                                |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `REPLICAS_core`              | Instances of the synchronization engine and core business logic (Django / backend).  *(Default: `1`)*.                                                                         |
| `REPLICAS_public`            | Nginx web servers for serving static files and package repositories.  *(Default: `1`)*.                                                                                        |
| `REPLICAS_worker`            | Celery background workers responsible for asynchronous processing.  *(Default: `1`)*.                                                                                          |
| `REPLICAS_tunnel`            | TCP/WebSocket tunnel relay servers for mTLS remote access.  *(Default: `1`)*.                                                                                                  |
| `REPLICAS_console`           | Administrative management web frontend (Vue/Quasar frontend).  *(Default: `1`)*.                                                                                               |
| `REPLICAS_pms`               | Instances for each package manager service enabled in `PMS_ENABLED` (`pms-apt`, `pms-yum`, `pms-pacman`, `pms-apk`, `pms-wpt`).  *(Default: `1`)*.                             |
| `REPLICAS_mcp_server`        | Instances of the MCP server (`mcp-server`) for natural-language queries from AI assistants.  *(Default: `1`)*.                                                                 |
| `REPLICAS_database_console`  | pgAdmin 4 console. Easily enabled or disabled with `migasfree-swarm consoles-dev` / `migasfree-swarm consoles-pro`.  *(Default: `1` in development, `0` in production)*. |
| `REPLICAS_datastore_console` | RedisInsight console. Managed alongside the other consoles with `migasfree-swarm consoles-dev` / `consoles-pro`.  *(Default: `1` in development, `0` in production)*.    |
| `REPLICAS_worker_console`    | Celery Flower console. Managed with `migasfree-swarm consoles-dev` / `consoles-pro`.  *(Default: `1` in development, `0` in production)*.                                |

#### Packaging, Analytics, Maintenance, and Proxy Services

| Variable             | Description                                                                                                                                                                                                    |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `PMS_ENABLED`        | Comma-separated list of package managers enabled on the server. Allows restricting managers based on distributions present in the fleet.  *(Default: `pms-apt, pms-yum, pms-pacman, pms-apk, pms-wpt`)*. |
| `TUNNEL_CONNECTIONS` | Maximum concurrent connection capacity of the multi-protocol relay tunnel (recommended between 10000 and 65000 with `ulimit -n 524288` in production).  *(Default: `50000`)*.                            |
| `BACKUP_CRON`        | Standard crontab syntax scheduling daily dumps of PostgreSQL and Redis databases (at midnight).  *(Default: `00 00 * * *`)*.                                                                          |
| `HTTP_PROXY`         | HTTP proxy URL used for outbound connections during image and ISO building (e.g., `http://proxy.acme.com:8080`).  *(Default: empty)*.                                                                          |
| `HTTPS_PROXY`        | HTTPS proxy URL for outbound connections during build tasks.  *(Default: empty)*.                                                                                                                              |
| `NO_PROXY`           | Comma-separated list of hostnames or IP addresses that should bypass the proxy (e.g., `localhost,127.0.0.1,.acme.com`).  *(Default: empty)*.                                                                   |
| `HAS_KEYBOARD`       | Determines if the runtime environment has interactive keyboard/console input.  *(Default: `true`)*.                                                                                                      |
| `TDA_SCHEDULE`       | Crontab-formatted schedule on which the TDA analysis service recalculates fleet similarity maps (3:00 AM by default, so it does not compete with daytime load).  *(Default: `0 3 * * *`)*.            |

#### Saturation Control and Queuing (Anti-Collapse Strategy)

These directives act as a circuit breaker when thousands of clients sync at the same time, protecting the database without dropping requests:

> **TIP:** **Your lifesaver after a power outage**: after a site-wide blackout or the first morning back from holidays, hundreds of machines try to sync in the same minute. With `SYNC_MAX_CONCURRENCY` and `SYNC_MAX_DB_LATENCY`, the server queues the overflow cleanly instead of knocking over PostgreSQL.

| Variable                      | Behavior and Operational Thresholds                                                                                                                 |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| `SYNC_MAX_DB_LATENCY`         | Maximum allowed database latency (seconds). If exceeded, incoming requests are automatically queued.  *(Default: `0.5`)*.                     |
| `SYNC_MAX_CORE_LOAD`          | Maximum CPU load percentage on `core` instances before considering the node saturated and diverting traffic to the queue.  *(Default: `90`)*. |
| `SYNC_MAX_CONCURRENCY`        | Maximum number of synchronizations processed concurrently from the queue.  *(Default: `50`)*.                                                 |
| `SYNC_QUEUE_PROCESS_INTERVAL` | Interval in seconds with which the dispatcher checks and drains queued requests.  *(Default: `30`)*.                                          |
| `METRICS_RECORDING_INTERVAL`  | Performance metrics sampling frequency in the cluster (seconds).  *(Default: `15`)*.                                                          |
| `METRICS_RETENTION_LIMIT`     | Metrics retention duration in Redis memory (4 hours).  *(Default: `14400`)*.                                                                  |

#### Minimal production `stack.conf` example

In a production deployment with managed certificates, database high availability, and restricted access to administrative consoles, `/stack.conf` takes a compact structure like the following (environment variable syntax with no spaces around `=`):

```ini
# /stack.conf (extracto mínimo recomendado en producción)
FQDN='migasfree.acme.com'
HTTPSMODE='auto'
MTLS='True'
NETWORK_MNG='192.168.10.0/24'
NETWORK_MCP='192.168.10.50'
RATE_LIMIT='100'
PMS_ENABLED='pms-apt,pms-yum,pms-wpt'
POSTGRES_HOST='pgpool'
POSTGRES_PRIMARY_NODE='worker-node-01'
REPLICAS_core='3'
REPLICAS_database_console='0'
REPLICAS_datastore_console='0'
REPLICAS_worker_console='0'
```

### Backend

The core of the migasfree backend (`core`), built on Django (complemented by the FastAPI microservices `manager` and `tda`), features a set of operational settings defined in its internal configuration package (`migasfree/settings/`).

#### Configuration Override (settings.py)

Instead of editing the server’s source code, you can customize both [standard Django (5.2) directives](https://docs.djangoproject.com/en/5.2/ref/settings/) (SMTP email, authentication, logging…) and migasfree-specific constants through an external override file:

- **Location in Datashare console**: `/conf/settings.py`

#### Computer Registration and Lifecycle

These constants govern how the backend admits, catalogs, and inventories workstations:

| Directive                           | Default Value and Operational Purpose                                                                                                                         |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_AUTOREGISTER`            | **Default**: `True`. Allows new clients contacting the server for the first time to automatically register into inventory.                                    |
| `MIGASFREE_DEFAULT_COMPUTER_STATUS` | **Default**: `'assigned'`. Initial status assigned to new computers. Options: `assigned`, `reserved`, `unknown`, `in repair`, `available`, or `unsubscribed`. |
| `MIGASFREE_HW_PERIOD`               | **Default**: `30`. Interval in days after which the client re-gathers and uploads the complete hardware inventory.                                            |
| `MIGASFREE_INVALID_UUID`            | **Default**:  *(list of UUIDs)*. List of clone or factory-defective motherboard UUIDs that migasfree invalidates to avoid collisions.                         |
| `MIGASFREE_COMPUTER_SEARCH_FIELDS`  | **Default**: `('id', 'name')`. Fields used to index and search computers in public API queries.                                                               |

#### Corporate Identity and Support

Defines contact info, branding, and visual notification timeout intervals:

| Directive                         | Default Value and Operational Purpose                                                                                                                                                                                           |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_ORGANIZATION`          | **Default**: `'My Organization'`. Corporate name displayed in headers, reports, and public interfaces.                                                                                                                          |
| `MIGASFREE_HELP_DESK`             | **Default**:  *(Contact text)*. Informative message, email, or support link displayed to users on error.                                                                                                                        |
| `MIGASFREE_SECONDS_MESSAGE_ALERT` | **Default**: `1800`. Threshold in seconds (30 minutes) after which an unfinished sync or lack of recent messages flags the computer as a **Delayed computer** in the Alert Center and expires active messages on the dashboard. |

#### Automatic Change Notifications

The server can automatically log and alert administrators upon changes in workstation identity or connectivity:

| Directive                       | Monitored Event (Default: False)                                                       |
|---------------------------------|----------------------------------------------------------------------------------------|
| `MIGASFREE_NOTIFY_NEW_COMPUTER` | Alerts upon onboarding and registration of a new workstation.                          |
| `MIGASFREE_NOTIFY_CHANGE_UUID`  | Alerts if the computer’s motherboard or UUID changes compared to the registered value. |
| `MIGASFREE_NOTIFY_CHANGE_NAME`  | Alerts if the operating system hostname changes.                                       |
| `MIGASFREE_NOTIFY_CHANGE_IP`    | Alerts if the computer connects from a different IP address than usual.                |

#### Scripting Languages for Properties and Faults

The `MIGASFREE_PROGRAMMING_LANGUAGES` variable defines supported code interpreters to evaluate dynamic property formulas and fault diagnostic scripts:

```python
# Intérpretes admitidos en /conf/settings.py
MIGASFREE_PROGRAMMING_LANGUAGES = (
    (0, 'bash'),
    (1, 'python'),
    (2, 'perl'),
    (3, 'php'),
    (4, 'ruby'),
    (5, 'cmd'),
    (6, 'powershell'),
)
```

#### Cryptography and Key Names

Identifies public and private key files (hosted in the internal key store) used for package signing and cryptographic security:

| Directive                    | Default File and Purpose                                                                           |
|------------------------------|----------------------------------------------------------------------------------------------------|
| `MIGASFREE_PUBLIC_KEY`       | **File**: `'migasfree-server.pub'`. RSA/JWT public key of the server.                              |
| `MIGASFREE_PRIVATE_KEY`      | **File**: `'migasfree-server.pri'`. RSA/JWT private key of the server.                             |
| `MIGASFREE_PACKAGER_PUB_KEY` | **File**: `'migasfree-packager.pub'`. Public key for package verification.                         |
| `MIGASFREE_PACKAGER_PRI_KEY` | **File**: `'migasfree-packager.pri'`. Private key for digitally signing packages and repositories. |

#### Microservices, Paths, and Rate Limiting

| Directive                            | Default Value and Purpose                                                                                          |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `MIGASFREE_MANAGER_URL`              | **Default**: `'http://manager:8080'`. Address of the FastAPI Manager microservice for tunnels and remote commands. |
| `MIGASFREE_STORE_TRAILING_PATH`      | **Default**: `'stores'`. Relative subdirectory for file stores and deployments.                                    |
| `MIGASFREE_REPOSITORY_TRAILING_PATH` | **Default**: `'repos'`. Relative subdirectory for software package repositories.                                   |
| `MIGASFREE_EXTERNAL_TRAILING_PATH`   | **Default**: `'external'`. Relative subdirectory for external resources and repositories.                          |
| `MIGASFREE_TMP_TRAILING_PATH`        | **Default**: `'tmp'`. Internal temporary subdirectory.                                                             |
| `API_V4_REGISTER_RATE_LIMIT_MAX`     | **Default**: `50`. Allowed registration requests for v4 clients within the time window.                            |
| `API_V4_REGISTER_RATE_LIMIT_WINDOW`  | **Default**: `30`. Time window in seconds for registration rate calculation.                                       |

#### Integrated External Actions (MIGASFREE_EXTERNAL_ACTIONS)

Allows embedding custom buttons and shortcuts in the migasfree web console to interact with computers directly from the browser:

```python
# Ejemplo de configuración de acciones remotas en /conf/settings.py
MIGASFREE_EXTERNAL_ACTIONS = {
    "computer": {
        "ping": {"title": "PING", "description": "Comprobar conectividad ICMP"},
        "ssh": {"title": "SSH", "description": "Conexión remota por consola segura"},
        "vnc": {"title": "VNC", "description": "Control remoto gráfico", "many": False},
        "sync": {"title": "SYNC", "description": "Forzar sincronización remota (migasfree sync)"},
        "install": {
            "title": "INSTALL",
            "description": "Instalar un paquete remoto",
            "related": ["deployment", "computer"],
        },
    },
    "error": {
        "clean": {"title": "Limpiar", "description": "Eliminar historial de fallos"},
    },
}
```

### Guidance by Deployment Profiles

With so many directives, a quick guide on which variables to adjust based on fleet characteristics is essential. The following recommendations complement the hardware sizing covered in Part IV (Production):

| Fleet Scenario                                                    | Directives worth reviewing                                                           | Practical Recommendation                                                                                                                                        |
|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Homogeneous fleet** (Debian/Ubuntu only)                        | `PMS_ENABLED`                                                                        | Limit active managers to `'pms-apt'`: fewer services, smaller attack surface.                                                                                   |
| **Thousands of workstations syncing at the start of the workday** | `SYNC_MAX_*`, `METRICS_RECORDING_INTERVAL`                                           | Increase `SYNC_MAX_CONCURRENCY` and monitor latency with `SYNC_MAX_DB_LATENCY`: the queue strategy will protect the database.                                   |
| **Server exposed to the Internet**                                | `HTTPSMODE`, `MTLS`, `NETWORK_MNG`, `RATE_LIMIT`                                     | Use `HTTPSMODE='auto'` (Let’s Encrypt) or `'manual'` with a corporate or commercial certificate, enable mTLS, and restrict management networks to your subnets. |
| **Administrators connecting from a private subnet**               | `NETWORK_MNG`                                                                        | Replace `0.0.0.0/0` with the corporate subnet (e.g. `192.168.1.0/24`).                                                                                          |
| **Remote branches with slow WAN**                                 | `TUNNEL_CONNECTIONS`, `BACKUP_CRON`                                                  | Size the tunnel for expected concurrency and schedule backups during off-peak hours.                                                                            |
| **Unneeded development consoles**                                 | `REPLICAS_database_console`, `REPLICAS_datastore_console`, `REPLICAS_worker_console` | Set them to `0` in production to free memory.                                                                                                                   |
| **High notification and audit volume**                            | `MIGASFREE_*` (backend), `POSTGRESQL_CONF`                                           | Tune `MIGASFREE_HW_PERIOD` and change alerts, and optimize `work_mem`.                                                                                          |

For the workstation counterpart, see Client Settings.

---

## 3. Client Configuration Reference (`migasfree.conf`, Env Vars, Lifecycle Hooks)

> The best way to predict the future is to invent it.
> — Alan Kay

Both your workstations and managed servers are where migasfree policies and deployments come to life. Their local tools give you room to adapt to any scenario: machines tucked behind a proxy, branch-office nodes on tight links, or scheduled hardware audits.

In this reference you will see the detailed settings and directives for the three components running on client machines:

1. **The synchronization and inventory client** (`migasfree-client`).
2. **The application catalog graphical interface** (`migasfree-play`).
3. **The secure remote access and tunnel agent** (`migasfree-agent`).

### migasfree-client

`migasfree-client` negotiates attributes with the server, builds dynamic repositories, installs software, and captures hardware inventory. All of its behavior starts in `migasfree.conf`.

#### Configuration File Location

The default location of the file depends on the operating system:

- **GNU/Linux**: `/etc/migasfree.conf`
- **Microsoft Windows**: `%PROGRAMDATA%\migasfree-client\migasfree.conf` (e.g., `C:\ProgramData\migasfree-client\migasfree.conf`).

> **TIP:** You can override the configuration file path at any time by setting the `MIGASFREE_CONF` environment variable before invoking client commands.

#### Directives in the [client] Section

The primary `[client]` section contains the following operational directives:

| Parameter              | Technical Description                                                                                                                                                                                                            |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Server`               | Address of the migasfree server. Accepts a simple format (`migasfree.example.com`, where HTTPS is assumed), a full URL (`https://migasfree.example.com:8443`), or HTTP for development.  *(Default: `https://localhost`)*. |
| `Project`              | Name of the deployment project. If unspecified, the client auto-detects the base OS distribution and version (e.g., `Debian-12` or `Ubuntu-24.04`).  *(Autodetected)*.                                                           |
| `Auto_Update_Packages` | When enabled (`True`), the client automatically updates packages during the regular synchronization process (`migasfree sync`).  *(Default: `True`)*.                                                                      |
| `Manage_Devices`       | Enables automatic management and configuration of peripheral devices and printers on the computer.  *(Default: `True`)*.                                                                                                   |
| `Upload_Hardware`      | Enables collecting and sending the hardware inventory to the server.  *(Default: `True`)*.                                                                                                                                 |
| `Computer_Name`        | Overrides the computer’s logical name in the migasfree database, regardless of the network hostname returned by `platform.node()`.  *(Default: OS Hostname)*.                                                                    |
| `Debug`                | Enables detailed execution logging and trace outputs in log files.  *(Default: `False`)*.                                                                                                                                  |
| `Proxy`                | Address and port of the corporate HTTP proxy server (e.g., `192.168.1.100:8080`).  *(Default: none)*.                                                                                                                            |
| `Package_Proxy_Cache`  | Address and port of the local or branch package caching server (e.g., `192.168.1.101:3142` with *apt-cacher-ng*).  *(Default: none)*.                                                                                            |

#### Directives in the [packager] Section

This optional section stores packaging credentials for the `migasfree upload` command (or its `migasfree-upload` binary):

| Parameter   | Function                                                                                        |
|-------------|-------------------------------------------------------------------------------------------------|
| `User`      | User with packager permissions on the migasfree server.  *(Prompted via CLI if not specified)*. |
| `Password`  | Password of the packager user.  *(Prompted via CLI if not specified)*.                          |
| `Project`   | Default target project for package uploads.  *(Prompted via CLI if not specified)*.             |
| `Store`     | Software store where generated binaries will be placed.  *(Prompted via CLI if not specified)*. |

#### Complete Example of migasfree.conf

```ini
# /etc/migasfree.conf
[client]
Server = https://migasfree.acme.com
Project = Debian-12
Auto_Update_Packages = True
Manage_Devices = True
Upload_Hardware = True
Package_Proxy_Cache = 192.168.10.20:3142
Debug = False

[packager]
User = packager_admin
Project = Debian-12
Store = default
```

#### Environment Variables (MIGASFREE_\*)

`migasfree-client` allows overriding any configuration directive via environment variables. This capability is especially useful in containerized deployments, continuous integration (CI/CD) pipelines, or one-off command-line tests without modifying the system’s `migasfree.conf` file.

| Environment Variable                    | Directive and Purpose                                                                       |
|-----------------------------------------|---------------------------------------------------------------------------------------------|
| `MIGASFREE_CONF`                        | Overrides the absolute path to the `migasfree.conf` file.                                   |
| `MIGASFREE_CLIENT_SERVER`               | Equivalent to `[client] Server`. Server URL or FQDN.                                        |
| `MIGASFREE_CLIENT_PROJECT`              | Equivalent to `[client] Project`. Assigned project name.                                    |
| `MIGASFREE_CLIENT_COMPUTER_NAME`        | Equivalent to `[client] Computer_Name`. Logical name for the computer.                      |
| `MIGASFREE_CLIENT_AUTO_UPDATE_PACKAGES` | Equivalent to `[client] Auto_Update_Packages`. Automatic updates (`True` / `False`).        |
| `MIGASFREE_CLIENT_MANAGE_DEVICES`       | Equivalent to `[client] Manage_Devices`. Peripheral management (`True` / `False`).          |
| `MIGASFREE_CLIENT_UPLOAD_HARDWARE`      | Equivalent to `[client] Upload_Hardware`. Physical inventory submission (`True` / `False`). |
| `MIGASFREE_CLIENT_PROXY`                | Equivalent to `[client] Proxy`. HTTP proxy server (`host:port`).                            |
| `MIGASFREE_CLIENT_PACKAGE_PROXY_CACHE`  | Equivalent to `[client] Package_Proxy_Cache`. Cache proxy server (`host:port`).             |
| `MIGASFREE_CLIENT_DEBUG`                | Equivalent to `[client] Debug`. Detailed debug traces (`True` / `False`).                   |
| `MIGASFREE_PACKAGER_USER`               | Equivalent to `[packager] User`. Packager user for uploading.                               |
| `MIGASFREE_PACKAGER_PASSWORD`           | Equivalent to `[packager] Password`. Packager user password.                                |
| `MIGASFREE_PACKAGER_PROJECT`            | Equivalent to `[packager] Project`. Target project for packaging.                           |
| `MIGASFREE_PACKAGER_STORE`              | Equivalent to `[packager] Store`. Target store for uploaded packages.                       |

##### Precedence Order

When a parameter is defined in multiple sources, the client applies this resolution order (from highest to lowest priority):

1. **Environment variables** (highest priority, override any other value).
2. **Command-line arguments** (parameters passed directly to the CLI).
3. **Configuration file** (directives read from `migasfree.conf`).
4. **Internal default values** (fallback mechanism in the absence of configuration).

> **NOTE:** Unlike other CLI utilities where command-line arguments take precedence over the environment, in `migasfree-client` environment variables win out to simplify injection in containers and automated *pipelines*; it is worth verifying this behavior in each deployment whenever both mechanisms are combined.

```bash
# Ejemplo: Sincronización puntual contra un servidor de pruebas en modo debug
sudo MIGASFREE_CLIENT_SERVER=https://test.migasfree.org MIGASFREE_CLIENT_DEBUG=True migasfree sync

# Ejemplo: Subida automatizada de paquetes en un pipeline de CI/CD
MIGASFREE_PACKAGER_USER=ci_bot MIGASFREE_PACKAGER_PASSWORD=secret migasfree upload -f pkg.deb
```

> **TIP:** **Debug without leaving clutter on disk**: whenever you need to investigate a one-off issue on a machine, run `sudo MIGASFREE_CLIENT_DEBUG=True migasfree sync` in your terminal instead of editing `/etc/migasfree.conf`. That way you avoid leaving `Debug = True` enabled and filling up the disk with logs.

#### Data Paths and System Logs

The client keeps its working directories and logs organized by platform:

| Item               | System Storage Paths                                                                                                           |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Log file           | **GNU/Linux**: `/var/tmp/migasfree.log`; **Windows**: `%WINDIR%\temp\migasfree.log`                                    |
| Software inventory | **GNU/Linux**: `/var/tmp/installed_software.txt`; **Windows**: `%PROGRAMDATA%\migasfree-client\installed_software.txt` |
| Machine attributes | **GNU/Linux**: `/var/tmp/computer_traits.json`; **Windows**: `%PROGRAMDATA%\migasfree-client\computer_traits.json`     |
| mTLS certificates  | **GNU/Linux**: `/var/migasfree-client/mtls/`; **Windows**: `%PROGRAMDATA%\migasfree-client\mtls\`                      |

#### Scheduled Execution with systemd

On servers or headless machines (where `migasfree-play` does not run), you can automate synchronization by configuring a systemd service and timer:

```ini
# /etc/systemd/system/migasfree-sync.service
[Unit]
Description=Sincronización desatendida de migasfree
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/migasfree sync
```

```ini
# /etc/systemd/system/migasfree-sync.timer
[Unit]
Description=Temporizador de sincronización periódica de migasfree

[Timer]
OnBootSec=5min
OnUnitActiveSec=2h
RandomizedDelaySec=10min
Persistent=true

[Install]
WantedBy=timers.target
```

Enable the timer with:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now migasfree-sync.timer
```

Do not skip `RandomizedDelaySec`: it spreads requests across a random window (for example, 10 or 15 minutes) so thousands of machines booting at the same hour do not slam your production servers all at once.

#### Extension Points and Lifecycle Hooks

`migasfree-client` provides directories where you can drop executable scripts to extend client behavior at three key moments during synchronization:

- `/usr/share/migasfree-client/pre-sync.d/`: Scripts executed before connecting to the migasfree server.
- `/usr/share/migasfree-client/post-sync.d/`: Scripts executed after completing synchronization and package installation or removal.
- `/usr/share/migasfree-client/events.d/`: Scripts that only run when some piece of data or attribute (*trait*) of the machine changes compared to the previous synchronization (for example, if the user, network, or tag changes).

##### Structure and Variables in events.d

Upon detecting a characteristic change, the client generates two context files in `/usr/share/migasfree-client/events.d/` and searches for scripts in the subfolder matching the modified prefix:

```text
/usr/share/migasfree-client/events.d/
├── .env                     # Variables del estado actual y previo
├── .json                    # Diferencias en formato JSON (diff)
└── USR/                     # Subcarpeta para eventos del prefijo USR
    └── notify-profile.sh    # Script ejecutable
```

The `.env` file exposes two variables for each characteristic:

- `TRAIT_<PREFIX>`: Contains the current value assigned after synchronization (e.g., `TRAIT_USR="teacher"`).
- `BEFORE_TRAIT_<PREFIX>`: Stores the value it held before synchronization (e.g., `BEFORE_TRAIT_USR="alumn"`).

Reactive Bash script example (`events.d/USR/notify-profile.sh`):

```bash
#!/bin/bash
# Cargar las variables de entorno del evento
source /usr/share/migasfree-client/events.d/.env

# Reaccionar si el usuario asignado al puesto ha cambiado
if [ "$TRAIT_USR" != "$BEFORE_TRAIT_USR" ]; then
    logger -t migasfree-event "Usuario cambiado: $BEFORE_TRAIT_USR -> $TRAIT_USR"
    # Ejecutar acciones operativas locales (ej. notificar en el escritorio o recargar un demonio)
fi
```

> **NOTE:** Scripts within these directories are executed in alphanumeric order. If a script in `pre-sync.d` exits with an error code, synchronization terminates immediately to preserve workstation integrity.
> **WARNING:** **Keep your hooks fast and time-bounded**: if a script in `pre-sync.d` hangs waiting on the network or a locked resource, it will freeze every scheduled sync on that machine. Write them idempotent, brief, and guarded with timeouts.

### migasfree-play

migasfree-play is the desktop graphical application that allows users to install software and devices from the catalog without needing superuser privileges.

#### Integration and Environment Variables

migasfree-play requires no complex manual configuration: it automatically discovers the server and project via the local client (`migasfree.conf`). For testing or dev environments, it supports the following environment variables:

| Variable               | Purpose                                                                                            |
|------------------------|----------------------------------------------------------------------------------------------------|
| `MFP_USER`             | Technical user to authenticate against the catalog REST API.  *(Default: `migasfree-play`)*. |
| `MFP_PASSWORD`         | Technical user password for access.  *(Default: `migasfree-play`)*.                          |
| `MFP_EXECUTIONS_LIMIT` | Simultaneous operations limit in the graphical execution queue.  *(Default: `5`)*.           |
| `MFP_QUASAR_PORT`      | Quasar/Vite development server port.  *(Default: `9999`)*.                                   |

### migasfree-agent

`migasfree-agent` is the resident service responsible for establishing secure TCP tunnels over WebSocket with the relay server, enabling remote assistance to computers behind firewalls or NAT without opening ports or requiring a public IP.

#### Zero Configuration and mTLS Reuse

To spare you per-machine maintenance, `migasfree-agent` **has no configuration file of its own**:

1. **Auto-discovery**: Upon startup, it queries client configuration (via `migasfree conf` and `migasfree info`) to obtain the server, computer ID (CID), and project.
2. **mTLS certificate reuse**: Automatically uses certificates issued in `/var/migasfree-client/mtls/` (or `%PROGRAMDATA%\migasfree-client\mtls\` on Windows) to establish the encrypted and authenticated tunnel.
3. **Multiplexed services without inbound port forwarding**: Multiplexes local support services over the outbound secure tunnel: **SSH** (port 22), **VNC** (port 5900), and **RDP** (port 3389). Since it is an outbound connection initiated by the agent towards the server (HTTPS/WSS traffic), no incoming open ports or port forwarding rules are needed on the workstation firewall or router.
4. **Restricted remote execution**: In addition to TCP tunnels, the agent only allows remote execution of the `migasfree` binary (without *shell* interpretation, blocking any other command or chaining with `;`, `&&`, or `|`).

With both server and endpoint finely tuned, you now hold the complete parameter reference to operate migasfree at any scale with confidence.

You can keep exploring practical use cases in the Cookbook, automate workflows with the REST API and AI Integration, check the CLI Reference, the PMS Reference, and Repositories and links, or review definitions in the Glossary.

---

## 4. Command-Line Interface (CLI) Quick Reference

> Make each program do one thing and do it well.
> — Doug McIlroy

Throughout the book, migasfree command-line tools are repeatedly invoked. This annex brings together the main subcommands and options of each utility into a single reference point, so you can resolve any doubts without having to reopen the chapter where they were introduced.

### migasfree-client (Command-Line InterfaceQuick Reference)

The `migasfree` client is the workstation convergence tool (see Chapter 16 (Client Environment)):

| Command                                                     | Description                                                                                  |
|-------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| `migasfree --help`                                          | Displays general help and available subcommands.                                             |
| `migasfree sync`                                            | Executes standard synchronization with the server (convergence cycle).                       |
| `migasfree --debug sync`                                    | Synchronizes while printing detailed traces on screen to diagnose issues.                    |
| `migasfree sync --force-upgrade`                            | Forces package upgrades ignoring the `Auto_Update_Packages` setting.                         |
| `migasfree sync --hardware`                                 | Synchronizes only the hardware inventory.                                                    |
| `migasfree sync --devices`                                  | Synchronizes only devices and printers.                                                      |
| `migasfree info` / `migasfree info -j`                      | Queries computer info registered on the server (in JSON with `-j`).                          |
| `migasfree attributes`                                      | Queries assigned attributes and computer CID identifier (`-j` or `--cid`).                   |
| `migasfree traits` / `migasfree traits <PREFIX>`            | Displays the characteristics (*traits*) consolidated by the server for the computer.         |
| `migasfree tags --get` / `--set <tag>`                      | Queries or assigns tags to the computer from the command line.                               |
| `migasfree label`                                           | Displays the computer ID label on screen (helpdesk support).                                 |
| `migasfree search <pattern>`                                | Searches available packages in assigned stores.                                              |
| `migasfree install <package>` / `migasfree purge <package>` | Installs or uninstalls packages regardless of the local PMS. |
| `migasfree conf`                                            | Queries or modifies local configuration (`/etc/migasfree.conf`) with `--json`.               |
| `migasfree import-mtls <file>`                              | Manually imports packaged mTLS certificates.                                                 |

### wpt (Windows Package Tool)

On Microsoft Windows workstations, `wpt` acts as the package manager integrated with migasfree (see Chapter 17 (Windows Environment)). The most common quick-operation commands are:

| Command                  | Description                                                                         |
|--------------------------|-------------------------------------------------------------------------------------|
| `wpt update`             | Downloads and verifies the signed indexes of the configured repositories.           |
| `wpt install <package>`  | Installs a WPT package, isolating its dependencies in its own `venv`.               |
| `wpt build .\<package>\` | Packages a local recipe (`pms/metadata.json` and scripts) into a `.tar.gz` archive. |

For the rest of the WPT subcommands (`upgrade`, `remove`, `search`, `info`, `list`) and the full comparison with APT, DNF, ZYpper, Pacman, and APK, see PMS Reference.

### migasfree-swarm

`migasfree-swarm` centralizes the Docker Swarm cluster lifecycle: stack deployment, security, topology, and backup (see Chapter 9 (Infrastructure)):

| Command                                            | Description                                                                       |
|----------------------------------------------------|-----------------------------------------------------------------------------------|
| `migasfree-swarm config`                           | Generates initial cluster configuration (`cluster.conf`).                         |
| `migasfree-swarm deploy` / `undeploy` / `redeploy` | Deploys, tears down, or reinstalls a service stack (`-all` suffix for all).       |
| `migasfree-swarm pull`                             | Pulls all service images.                                                         |
| `migasfree-swarm consoles-dev` / `consoles-pro`    | Enables or disables the development consoles (Flower, pgAdmin, and RedisInsight). |
| `migasfree-swarm secret`                           | Displays console access credentials.                                              |
| `migasfree-swarm url-admin-certificate`            | Generates a one-time URL to issue the administration certificate.                 |
| `migasfree-swarm join-worker` / `leave`            | Adds a worker node to the cluster or leaves the current node.                     |
| `migasfree-swarm backup` / `restore`               | Performs or restores PostgreSQL and Redis dumps.                                  |
| `migasfree-swarm prune`                            | Removes orphaned (*dangling*) images from the node.                               |
| `migasfree-swarm info`                             | Displays cluster and stack information.                                           |

### Packaging and Publishing Packages

Uploading packages to the server is done from an authorized packaging workstation via `migasfree upload` (or its binary `migasfree-upload`), specifying the file, project, and target store (see Chapter 7 (Packaging)):

```bash
migasfree upload -f mi-paquete_1.0_all.deb -j Proyecto-Base -s almacen
```

### Quick Diagnostics in Swarm and Pgpool-II (PCP)

Essential commands on the *Manager* node to inspect services, logs, and production database cluster status (see Chapter 20 and Chapter 22):

| Command                                                                      | Description                                                                             |
|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| `docker node ls` / `docker service ls`                                       | Shows Swarm cluster nodes and the active replicas of each service.                      |
| `docker service ps --no-trunc <STACK>_<svc>`                                 | Inspects restarts, node placement, and the exact failure reason of a service.           |
| `docker service logs -f --tail 100 <STACK>_<svc>`                            | Streams the last 100 log lines of a container in real time (`core`, `proxy`, `worker`). |
| `docker exec -it <pgpool> pcp_node_info -h localhost -U migasfree -w`        | Checks the role (`primary`/`standby`) and status (`up`/`down`) of each PostgreSQL node. |
| `docker exec -it <pgpool> pcp_attach_node -h localhost -U migasfree -w <id>` | Manually reattaches a recovered PostgreSQL replica in Pgpool-II.                        |

### migasfree-agent and migasfree-play

- **migasfree-agent**: resident service that opens mTLS-based reverse WebSocket tunnels for remote access (SSH, VNC, RDP). It has no direct commands; its remote execution is restricted by design to the `migasfree` binary (see Client Settings).
- **migasfree-play**: graphical self-service application (Electron, Vue, and Quasar) configured via environment variables; it is not administered from the command line (see Chapter 16 (Client Environment)).

To review the directives behind these commands, head to Server Settings and Client Settings, check the native commands for each package manager in PMS Reference, explore the source code in Repositories and links, or look up any concept in the Glossary.

---

## 5. REST API & Programmatic Automation Reference

> Automation is not just about doing things faster, but about making them reliable, repeatable, and scalable.
> — Anonymous.

The REST API exposed by the `core` service constitutes migasfree’s most powerful programmatic interface. Through it, you can query inventory status, manage deployment policies, assign attributes, and automate any integration with third-party corporate systems (such as ticketing tools, CMDBs, or monitoring systems).

In this annex you will find the authentication mechanisms, the structure of requests and responses, and practical examples in Bash (with `curl` and `jq`) and Python.

### Token-Based Authentication

To consume the API securely from external scripts or applications, migasfree uses user *token* authentication. Each request must include the `Authorization` HTTP header in the format:

```text
Authorization: Token <tu_token_secreto>
```

> **NOTE:** In addition to the traditional static token (`POST /token-auth/` with `Authorization: Token <token>`, ideal for scripts and `cron` jobs), the v5 API also supports **JWT** (`POST /token-auth-jwt/` by sending the `Authorization: Bearer <jwt>` header), designed for applications or integrations that prefer short-lived temporary tokens.

#### Obtaining the Access Token

There are two ways to obtain an API token:

1. **From the web management console**: By accessing your user profile in the web interface (`console`) and viewing or generating the API key (*API Token*).
2. **Via an HTTP request to the authentication endpoint**:

   ```bash
   curl -X POST https://<FQDN>/token-auth/ \
     -H "Content-Type: application/json" \
     -d '{"username": "tu_usuario", "password": "tu_password"}'
   ```

   The response will return a JSON object containing the access token:

   ```json
   {
     "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
   }
   ```

> **WARNING:** **Token security and rotation in production**

An API token inherits the exact RBAC permissions of its user and **does not expire automatically**. To avoid permanent exposures in integrations and CI/CD pipelines:

- Issue tokens on dedicated least-privilege service accounts (for example, `Reader` for inventory queries or `Packager` to automate uploads), never on the cluster superuser.
- Inject the token through secret variables in your CI/CD environment or secrets manager, never hardcoded in plaintext inside scripts in Git.
- Schedule periodic rotation (regenerating the key under *Configuration > User Profiles*) and immediately revoke or disable the user upon any leak or staff turnover.
- Always validate the server TLS certificate in production by passing the corporate CA (`--cacert` in `curl` or `verify=CA_CERT` in `requests`), as shown in the examples below. Avoid `curl -k` or `verify=False` outside one-off lab tests (see the operational threat model in Chapter 20).

### Interactive Exploration with Swagger / OpenAPI

The migasfree server incorporates an interactive documentation interface based on OpenAPI (Swagger). To explore it, open in your browser:

> `https://<FQDN>/docs/` (or access it from `https://<FQDN>/status` and click on **core**).

This interactive interface is indispensable when building integrations. With it you can:

- **Perform live tests**: Execute real HTTP requests directly against the server from the browser to understand the JSON response structure.
- **Inspect data schemas**: Learn field data types, mandatory fields, and expected formats.
- **Debug status codes**: Become familiar with success responses (200, 201) and common errors (400 Bad Request, 401/403 Auth, 404 Not Found).
- **Copy payloads**: Obtain ready-to-use JSON templates for `POST` or `PUT` requests in external scripts.

If you integrate AI assistants during development, see MCP Annex to connect them directly to the live API schema and database.

### API Structure and Conventions

- **Format**: All responses and payloads are exchanged in JSON format (`Content-Type: application/json`).
- **Pagination**: Resource lists accept the `limit` and `offset` query parameters to paginate large volumes of data:

  ```text
  https://<FQDN>/api/v1/token/computers/?limit=50&offset=100
  ```

- **Search and filtering**: Most endpoints support text searches with the `search` parameter (for example, `?search=laptop-sales`) and direct filtering by fields (for example, `?project=<id>` or `?status=assigned`; check `/docs/` to verify the exact filtering parameters by identifier or name).

### Main Resources

The most commonly used endpoints for automated administration are:

- **`/api/v1/token/computers/`**: Query and manage computer inventory (hostname, IP, hardware, last synchronization timestamp, assigned attributes, etc.).
- **`/api/v1/token/attributes/`**: Creation and query of attributes (tags, logical formulas, and membership criteria).
- **`/api/v1/token/deployments/`**: Definition of package deployment policies and computer assignment rules.
- **`/api/v1/token/packages/`**: Catalog of software packages available in repositories.
- **`/api/v1/token/projects/`**: Projects and distributions managed by the server.

### Practical Examples

#### Example 1: Querying Computers via Bash and curl

The following Bash script queries the list of registered computers and extracts their name, status, and last synchronization date by processing the JSON output with `jq`:

```bash
#!/usr/bin/env bash
set -euo pipefail

FQDN="migasfree.acme.com"
CA_CERT="/usr/local/share/ca-certificates/ca-${FQDN}.crt"
TOKEN="${MIGASFREE_API_TOKEN:?Define MIGASFREE_API_TOKEN antes de ejecutar}"

curl -s --cacert "${CA_CERT}" \
  -H "Authorization: Token ${TOKEN}" \
  -H "Content-Type: application/json" \
  "https://${FQDN}/api/v1/token/computers/?limit=20" \
  | jq -r '.results[] | "\(.id)\t\(.name)\t\(.status)\t\(.sync_end_date)"'
```

You will get output similar to this:

```text
1   debian13        assigned        2026-08-24T12:57:02.792475+02:00
2   mci-builder     assigned        2026-08-21T10:30:19.336690+02:00
```

#### Example 2: Automation and Pagination in Python

The following Python script uses the `requests` library while validating the CA certificate and automatically iterates through every page (`next`) to list the full inventory:

```python
import os
import requests

FQDN = "migasfree.acme.com"
CA_CERT = f"/usr/local/share/ca-certificates/ca-{FQDN}.crt"
TOKEN = os.environ["MIGASFREE_API_TOKEN"]
url = f"https://{FQDN}/api/v1/token/computers/?limit=100"

headers = {
    "Authorization": f"Token {TOKEN}",
    "Content-Type": "application/json",
}

computers = []
while url:
    response = requests.get(url, headers=headers, verify=CA_CERT, timeout=15)
    response.raise_for_status()
    data = response.json()
    computers.extend(data.get("results", []))
    url = data.get("next")

print(f"Total de ordenadores recuperados: {len(computers)}")
for pc in computers:
    print(f"- ID: {pc.get('id')} | Nombre: {pc.get('name')} | Estado: {pc.get('status')}")
```

You will get output similar to this:

```text
Total de ordenadores recuperados: 2
- ID: 1 | Nombre: debian13 | Estado: assigned
- ID: 2 | Nombre: mci-builder | Estado: assigned
```

#### Example 3: JWT Authentication and Modifying a Computer (PATCH)

When you prefer temporary tokens (JWT) and need to modify a resource—for example, changing a broken computer’s status to *In repair* or assigning tags to it—you can combine `POST /token-auth-jwt/` with `PATCH`:

```bash
#!/usr/bin/env bash
set -euo pipefail

FQDN="migasfree.acme.com"
CA_CERT="/usr/local/share/ca-certificates/ca-${FQDN}.crt"
CID="42"
USER="${MIGASFREE_USER:?Define MIGASFREE_USER}"
PASS="${MIGASFREE_PASS:?Define MIGASFREE_PASS}"

# 1. Obtener un token JWT de corta duración (payload construido de forma segura con jq)
PAYLOAD=$(jq -n --arg u "${USER}" --arg p "${PASS}" \
  '{username: $u, password: $p}')
JWT=$(curl -s --cacert "${CA_CERT}" -X POST \
  -H "Content-Type: application/json" \
  -d "${PAYLOAD}" \
  "https://${FQDN}/token-auth-jwt/" | jq -r '.access // .token')

# 2. Actualizar el estado del equipo y asignarle etiquetas (IDs de atributo)
curl -s --cacert "${CA_CERT}" -X PATCH \
  -H "Authorization: Bearer ${JWT}" \
  -H "Content-Type: application/json" \
  -d '{"status": "in repair", "tags": [12, 18]}' \
  "https://${FQDN}/api/v1/token/computers/${CID}/" | jq '{id, name, status, tags}'
```

If you want to run ad-hoc queries in natural language without writing code, check out the AI Integration annex. To fine-tune network security or registration policies on the server, see Server Settings.

---

## 6. Model Context Protocol (MCP) AI Integration

> Artificial intelligence is the new electricity.
> — Andrew Ng

In Chapter 10 (Stack) we introduced the `mcp-server` service, the platform component that implements the open [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) standard. Through it, artificial intelligence assistants (such as Antigravity, Claude Desktop, or Cursor) can query the fleet securely and in natural language. This annex details the capabilities exposed by the server, the steps to connect an assistant, and a collection of practical, ready-to-use queries.

### MCP Server Capabilities

The MCP server exposes three fundamental protocol primitives: **tools**, **resources**, and **instruction templates** (*prompts*).

#### Tools

Tools allow the AI agent to perform dynamic queries against the infrastructure:

- **db_query**: Executes arbitrary SQL `SELECT` queries directly against the migasfree PostgreSQL database. The server strictly validates that the statement is read-only and enforces the restrictions of the `mcp_ro` role.
- **read_doc**: Compatibility tool for clients that do not support direct reading of MCP resources. It lets you query or list the server’s technical documents (such as the database schema, architecture, or API specifications).

#### Resources

Resources provide live documentation and continuous technical context to language models via URI schemes (`<STACK>://docs/...`):

- **documentation_index.md**: Master index of available technical documentation.
- **db_schema.md**: Complete relational structure of the database (tables, columns, data types, and foreign keys).
- **migasfree-user-manual.md**: Official user manual converted to Markdown.
- **migasfree_architecture.md**: Technical description of service architecture and data flow.
- **github_repositories.md**: Catalog of all official repositories in the migasfree ecosystem (see also Repositories and links).
- **api_core.md** and **api_manager.md**: OpenAPI specifications for server REST interfaces.
- **faq.md**: Troubleshooting guide and frequently asked questions about the platform.

#### Instruction Templates (*Prompts*)

The server includes predefined templates that guide the assistant through common management tasks:

- **analyze_fleet**: Performs an in-depth analysis of the computer fleet (distribution by status, assigned projects, recent activity, and computers that have not synchronized).
- **find_sync_errors**: Diagnoses errors and disruptions in workstation synchronizations.
- **query_builder**: Assists in crafting accurate SQL queries from natural language questions.

### Connecting from MCP Clients

Because MCP is an open standard built on **SSE** (*Server-Sent Events*) transport, you can connect any compatible client or assistant to the migasfree server in three steps:

1. **Enable network access in migasfree**: For security reasons, MCP server access is restricted to local connections (`127.0.0.1`) by default. To authorize connections from the machine running your MCP client, edit `stack.conf` and define the allowed IP address or CIDR range:

   ```ini
   NETWORK_MCP='192.168.1.50'  # O un rango CIDR como '192.168.1.0/24'
   ```

   Apply the changes to the cluster with:

   ```bash
   migasfree-swarm deploy
   ```

2. **Install the CA certificate (if you use custom certificates)**: If your server uses its own certificate authority instead of Let’s Encrypt, install it on the machine where your MCP client runs:

   ```bash
   sudo wget --no-check-certificate -O /usr/local/share/ca-certificates/ca-<FQDN>.crt https://<FQDN>/pool/install/ca-<FQDN>.crt
   sudo update-ca-certificates --fresh
   ```

   > **NOTE:** Since Node.js and Electron-based clients do not always consult the OS system certificate store by default, point Node.js to the certificate path using the `NODE_EXTRA_CA_CERTS` environment variable (e.g., in `~/.bashrc`):

   ```bash
   export NODE_EXTRA_CA_CERTS=/etc/ssl/certs/ca-certificates.crt
   ```

   In isolated lab environments or local testbeds without a public domain, you can use unencrypted HTTP (`http://<FQDN>/mcp/sse`), but in production you should always use HTTPS.

3. **Register the SSE endpoint in your MCP client**: Add the remote server definition to your client’s MCP configuration file (the URL field is usually named `url` or `serverUrl` depending on the tool):

   ```json
   {
     "mcpServers": {
       "migasfree": {
         "url": "https://<FQDN>/mcp/sse",
         "disabled": false
       }
     }
   }
   ```

   As a quick reference depending on your client:

   - **Antigravity**: add the entry above to `~/.gemini/config/mcp_config.json` (user-wide) or to `.agents/mcp_config.json` (project-only) using the `url` key (in earlier versions it was called `serverUrl`). If your client version no longer supports SSE connections directly and throws a connection error, you can use a local adapter like `mcp-remote` to bridge the server and the assistant.
   - **Claude Desktop, Cursor, or VS Code**: declare the server in its JSON MCP configuration file (typically `claude_desktop_config.json` or `mcp.json`) specifying SSE transport and the endpoint URL.
   - **Local and \*open source\* clients** (such as Open WebUI, Continue, or MCP-compatible CLI clients): point them to the same SSE endpoint backed by self-hosted models (for example, with Ollama or vLLM).

Once connected, the assistant will automatically have access to all server tools, resources, and prompt templates to query the fleet status in real time.

### Security, Privacy, and GDPR

Connecting a language model to your production database unlocks tremendous diagnostic capabilities, but it also requires sound security judgment. Before enabling `mcp-server` in a real environment, keep the difference between integrity and confidentiality firmly in mind:

- **What `mcp_ro` protects and what it does not**: The read-only PostgreSQL user prevents any accidental writes, alterations, or deletions on the platform. However, **it still lets the model read** the full inventory: computer names, IP addresses, authenticated users with their full names, installed software, and fault logs. Read-only guarantees integrity, not anonymization.
- **Cloud models vs. local (on-premise) models**: When you use a commercial cloud LLM, query results returned by `db_query` leave your network perimeter toward external providers. In public administrations, educational institutions, and organizations subject to **GDPR** (or frameworks such as Spain’s *Esquema Nacional de Seguridad* / ENS), follow three practical safeguards:
  1. **Prefer local models or private infrastructure**: If you need to query tables containing personal user data or sensitive internal topology, rely on local engines (Ollama, vLLM) or private deployments with contractual no-retention and no-training guarantees.
  2. **Apply data minimization**: Ask the assistant for aggregated queries, counts, and metrics grouped by project, package, or attribute rather than dumping nominal lists of users or IP addresses unless strictly necessary.
  3. **Lock down the perimeter with `NETWORK_MCP` and TLS**: Restrict `NETWORK_MCP` strictly to authorized administration IPs or subnets (never open it to `0.0.0.0/0` in production) and always enforce HTTPS with a valid certificate.

> **WARNING:** Having a read-only `mcp_ro` role does not anonymize data or prevent exfiltration to an external service. Review which tables and columns you expose before connecting a cloud model in GDPR-regulated environments.

### Support self-sufficiency

When a question about migasfree pops up (which table stores a piece of data, which API *endpoint* to use, or why a synchronization is failing), you used to have to post to the community or wait for the developers to reply. With `mcp-server`, you resolve most of those questions on the spot, right from your own assistant:

- **Instant answers:** check the official manual, the FAQ, the database schema, and the API without having to rely on anyone else.
- **Diagnostics with real data:** instead of asking blindly what is happening in your fleet, you cross-reference inventory, packages, and logged errors in plain language.
- **Cleaner escalation:** you spare the developers repetitive queries and, if you uncover a real bug in the product, you pass it along with the context already clear.

### Use Cases and Natural Language Queries

Once the MCP server is connected, the AI assistant acts as an analytical copilot over your migasfree infrastructure. You can ask it direct questions in natural language without knowing SQL syntax, REST API calls, or the internal table structure.

The language model queries context resources (such as `db_schema.md` or technical documentation), formulates the necessary read-only queries, executes them using `db_query`, and synthesizes answers into reports, tables, or actionable explanations.

A few practical examples of what you can ask it:

- **Hardware audit and inventory**:
  - Show a list of computers with less than 16 GB of RAM.
  - What are the most common processor manufacturers and models in our computer fleet?
  - Identify computers that have more than one active network interface.
- **Software and deployment control**:
  - Which computers have the `nano` package installed and what version do they have?
- **Operational health and synchronization monitoring**:
  - Which computers haven’t synchronized with the server in over 30 days?
  - Analyze synchronization errors and failures recorded in the last 24 hours and summarize the main root causes.
  - Are there computers that started a synchronization but failed to finish it properly?
- **Segmentation, tags, and statistics**:
  - Generate a table showing the distribution of computers grouped by operating system, version, and architecture.
  - How many computers have the `FLV-LXDE` attribute assigned?
- **Documentation queries**:
  - Explain how migasfree works for a newcomer.
  - What does “fun with migasfree” say regarding a “fried egg”?
- **API queries**:
  - Which endpoint should I use to list projects, and what parameters does it accept?
  - Show an example using `curl` to authenticate via JWT token and query registered computers.
  - How is the JSON payload structured to create a new deployment via the API?
- **PostgreSQL database schema queries**:
  - Which tables store synchronization info and which foreign keys relate them to computers?
  - Describe the columns and data types of the computers table.
  - Which tables are related to hardware inventory?

#### End-to-End Examples: Question, SQL on `mcp_ro`, and Response

To see what happens under the hood when you ask a natural-language question, these two examples show the read-only SQL query the assistant runs via `db_query` and the summary it returns:

1. **Computers Not Synchronized for Over 30 Days**
   - **Question:**  *“Which assigned computers have not synchronized for over 30 days, grouped by project?”*
   - **SQL executed against `mcp_ro`:**

     ```sql
     SELECT p.name AS project,
            COUNT(*) AS stale_computers,
            MIN(c.sync_end_date) AS oldest_sync
     FROM client_computer c
     JOIN core_project p ON p.id = c.project_id
     WHERE c.status = 'assigned'
       AND c.sync_end_date < NOW() - INTERVAL '30 days'
     GROUP BY p.name
     ORDER BY stale_computers DESC;
     ```

   - **Assistant summary response:**

     ```text
     Se han detectado 14 equipos asignados sin sincronizar desde hace más de 30 días:
     - AZL-24: 9 equipos (última sincronización más antigua: 2026-09-14)
     - WIN-11: 5 equipos (última sincronización más antigua: 2026-10-02)
     ```

2. **Version Audit of a Specific Package**
   - **Question:**  *“How many computers have Firefox installed and which versions are currently running?”*
   - **SQL executed against `mcp_ro`:**

     ```sql
     SELECT pkg.version,
            COUNT(DISTINCT ph.computer_id) AS computers
     FROM client_packagehistory ph
     JOIN core_package pkg ON pkg.id = ph.package_id
     WHERE pkg.name = 'firefox-esr'
       AND ph.uninstall_date IS NULL
     GROUP BY pkg.version
     ORDER BY computers DESC;
     ```

   - **Assistant summary response:**

     ```text
     Distribución actual de firefox-esr en el parque:
     - 128.10.0esr-1~deb12u1: 412 equipos (96,5 %)
     - 128.8.0esr-1~deb12u1:   15 equipos (3,5 % — revisar errores de sincronización)
     ```

With these capabilities, the assistant becomes a co-pilot capable of auditing the fleet, explaining the platform, and drafting diagnostics on the fly. To see how this server is used in operational incident troubleshooting, see Chapter 22 (Observability).

---

## 7. Practical Recipes & Deployment Playbooks

> What we have to learn to do, we learn by doing.
> — Aristotle

This annex gathers a set of practical recipes to guide you through real-world scenarios and show you how to combine migasfree’s building blocks.

While not meant to be exhaustive, it provides the mental and practical framework you need to manage the system. To get the most out of it, keep two key principles in mind:

- **Keep projects to a minimum**: Even though each recipe mentions a specific project, in real environments it is best to limit the number of projects to one per base distribution (such as Ubuntu 24.04 or Windows 11). Diversification by site, classroom, or department should be handled dynamically through **Attributes** and **Formulas**.
- **Follow a three-phase methodology**:
  1. **Client research**: First solve and validate the requirement on a test machine by identifying the affected commands and files.
  2. **Packaging**: Automate the solution by packaging it (as software or a formula) in the migasfree repository.
  3. **Deployment**: Design the server-side strategy by defining the targets (attributes and formulas) and execution schedule.

One final note: researching and packaging software takes time. Artificial Intelligence is an excellent ally for speeding up both phases; take full advantage of it, but always understand and stay in control of what you run.

### Firefox ESR

- **Objective**: Ensure that all workstations have Firefox ESR configured with corporate bookmarks, telemetry disabled, and mandatory security extensions (such as uBlock Origin), without allowing the user to disable them.

  > **TIP:** You can copy and paste this objective directly into an AI agent: it will generate the appropriate `policies.json` file instantly. If anything fails or your Firefox version differs, describe the issue in the *prompt* and the AI will quickly adjust the structure.

- **Implementation with migasfree**:
  1. **Policy file generation**: Create the browser’s `policies.json` file:

     ```json
     {
       "policies": {
         "DisableTelemetry": true,
         "DisableFirefoxStudies": true,
         "EnableTrackingProtection": {
           "Value": true,
           "Locked": true
         },
         "Bookmarks": [
           {
             "Title": "Portal del Empleado",
             "URL": "https://portal.acme.com",
             "Placement": "toolbar"
           }
         ],
         "ExtensionSettings": {
           "uBlock0@raymondhill.net": {
             "installation_mode": "force_installed",
             "install_url": "https://addons.mozilla.org/firefox/downloads/latest/ublock-origin/latest.xpi"
           }
         }
       }
     }
     ```

  2. **Packaging**: Create the `acme-firefox-policy_1.0_all.deb` package including this file so it gets installed at `/usr/lib/firefox-esr/distribution/policies.json`. Rely on what you learned in Chapter 7, where we created the `acme-test-files` package (or ask an AI agent to use `acme-test-files` as a base to generate it for you, but always make sure to understand its inner workings).
  3. **Release and deployment**: Upload the package to the server (`migasfree upload`) and assign it to the base deployment for all computers (`SET-All Systems`). On the next synchronization, every browser will apply the policy with no exceptions.

  > **NOTE:** Keeping your package sources in Git (GitLab, GitHub, or similar) pays off from day one: you always know who changed what and when, you can undo a mistake in seconds, and it makes teamwork effortless. Later on, it will also let you automate building and uploading the package to several migasfree projects every time you release a new version.

### External Source Deployments

Common production configurations for external sources:

#### Configuration examples for external-source deployments

| Deployment                | Base URL / Suite / Components                                                                        | Frozen   | Options / Notes                                       |
|---------------------------|------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------|
| **Ubuntu Noble Base**     | `http://es.archive.ubuntu.com/ubuntu` | `noble` | `main restricted universe; multiverse`          | Yes      | `[arch=amd64]`                                        |
| **Ubuntu Noble Security** | `http://es.archive.ubuntu.com/ubuntu` | `noble-security` | `main restricted universe; multiverse` | No       | `Expiration: 1440` min, `[arch=amd64]`                |
| **Debian Bookworm Base**  | `http://deb.debian.org/debian` | `bookworm` | `main contrib non-free non-free-firmware`              | Yes      | `[arch=amd64]`                                        |
| **PPA Launchpad**         | `https://ppa.launchpadcontent.net/<author>/<ppa>/ubuntu` | `noble` | `main`                          | Yes      | `[arch=amd64]`                                        |
| **Fedora Base (RPM)**     | `https://download.fedoraproject.org/pub/fedora/linux/releases` | `40` |; `Everything/x86_64/os`   | Yes      | `gpgcheck=1` and `gpgkey=file:///etc/pki/rpm-gpg/...` |
| **Alpine Linux (APK)**    | `https://dl-cdn.alpinelinux.org/alpine` | `v3.20` | `main community`                                 | Yes      | —                                                     |
| **Federated source**      | `http://<central-server>/public/<project>/stores/<store>` | `<central-deployment>` | `PKGS`          | Yes      | Link between central server and remote site           |

### Printers

- **Objective**: Ensure that any computer (laptop or desktop) automatically installs the `PRN-555` laser printer upon connecting to network segment `192.168.3.0/27`.
- **Implementation with migasfree**:
  1. **Formula**: The default server formula `Network` works out of the box. When a computer connected to this segment synchronizes, the server automatically assigns it the `NET-192.168.3.0/27` attribute. We do not need to do anything here.
  2. **Association**: In **Devices > Devices**, edit printer `PRN-555` and, under its **Logical devices** section, assign the **Attribute** `NET-192.168.3.0/27` to the desired capabilities (e.g., Black/White and Duplex).
  3. **Automatic convergence**: Upon booting any computer, the migasfree client synchronizes, detects membership in the network segment, and installs the printer with its drivers and CUPS queues instantly, without technical intervention. If the computer later connects to another segment, that printer will be magically uninstalled.

  > **NOTE:** We achieved the objective by associating only the essential elements (the printer with the network segment), without having to craft complex rules or manual scripts. With migasfree you focus on the what, not the how.

### Zero-Day

- **Objective**: Following the publication of a critical vulnerability with an active exploit (*Zero-Day*) in OpenSSH ([RegreSSHion](https://www.qualys.com/2024/07/01/cve-2024-6387/regresshion.txt), CVE-2024-6387, affecting versions **8.5p1 to 9.7p1**), automatically detect vulnerable computers and apply the urgent mitigation (`LoginGraceTime 0` in `sshd_config`).

- **Implementation with migasfree**:
  1. **Packaging the mitigation**: As a temporary workaround while the distribution releases the patched version, we create the package `acme-cve-2024-6387_1.0_all.deb`. It simply includes the file `/etc/ssh/sshd_config.d/00-cve-2024-6387.conf` in the package. Its contents will be:

     ```text
     LoginGraceTime 0
     ```

     In the package’s post-installation script (`postinst`), we restart the `sshd` service so the new configuration takes effect immediately. Keep in mind that `LoginGraceTime 0` is a temporary emergency mitigation: removing the authentication timeout can make connection exhaustion (*DoS*) easier if the SSH port is exposed directly to the Internet, so remove it as soon as you apply the patched OpenSSH release.

  2. **Detection formula**: We add a formula that evaluates the `openssh-server` package version on the client and creates the attribute `CVE-2024-6387` if found within the affected range:

     ```python
     import re
     from migasfree_client.utils import get_package_version

     version = get_package_version("openssh-server")[0]
     if version:
         match = re.search(r'(\d+)\.(\d+)p\d+', version)
         if match:
             ver = (int(match.group(1)), int(match.group(2)))
             if (8, 5) <= ver < (9, 8):
                 print('2024-6387~Vulnerable a RegreSSHion')
                 exit()

     print("None")
     ```

  3. **Deployment**: We upload the package to the server and create a deployment configuring the following parameters:
     - **Name**: `CVE-2024-6387`
     - **Project**: The one corresponding to our environment.
     - **Included attributes**: `CVE-2024-6387` (this indicates who is affected).
     - **Source**: Internal
     - **Available packages**: `acme-cve-2024-6387_1.0_all.deb` (to release the package).
     - **Packages to install**: `acme-cve-2024-6387` (to enforce its installation).
  4. **Synchronization**: We trigger the synchronization command from the web management console to the entire fleet. Only vulnerable workstations will apply the vaccine and restart `sshd` in real time.
  5. **Disable**: Once the base distribution publishes the package with the bug fixed, disable the **Deployment** and the **Formula** to save unnecessary work on both clients and server.

  > **NOTE:** By combining version detection formulas with the attribute assignment engine, you avoid modifying immune machines while maintaining precise control and traceability.

### Hardware Inventory (SSD vs. HDD)

- **Objective**: Obtain accurate fleet information by identifying which computers have solid-state drives (SSD) and which still retain rotational mechanical drives (HDD) to plan hardware renewal campaigns.
- **Implementation with migasfree**:
  1. **Inspection formula**: In **Configuration > Formulas**, we create a **List Class** formula named `Store` with prefix `STR` that inspects the disks and returns the components separated by commas:

     ```python
     import glob
     import os

     disks = set()
     for disk in glob.glob('/sys/block/sd*') + glob.glob('/sys/block/nvme*'):
         # Ignorar dispositivos virtuales o bucles
         if os.path.exists(f'{disk}/queue/rotational'):
             try:
                 with open(f'{disk}/queue/rotational') as f:
                     if f.read().strip() == '1':
                         disks.add('HDD~Disco Mecánico')
                     else:
                         disks.add('SSD~Disco Estado Sólido')
             except OSError:
                 pass

     print(' , '.join(sorted(disks)))
     ```

  2. **Automatic inventory**: On the next synchronization, migasfree will automatically assign the corresponding attributes to the computer (e.g., if a machine has an SSD for the system and a secondary HDD for data, it will receive both attributes simultaneously).
  3. **List export**: Getting the exact list of computers still running mechanical drives is as simple as navigating to **Data > Attributes**, editing the `STR-HDD` attribute, opening its **Related Computers**, and exporting the result to a CSV file to work with it in a spreadsheet.
  4. **Completion and cleanup**: Once the SSD upgrade is complete, turn off the **Formula** on the server so clients stop evaluating it on every synchronization.

  > **NOTE:** By configuring the formula as **List Class**, the migasfree backend splits the comma-separated string returned by the script and increments/assigns each attribute independently. This allows recording hybrid configurations (SSD + HDD) cleanly and declaratively, facilitating quick list exports for decision making.
  > **TIP:** **Alternative with Artificial Intelligence and MCP**: Since the hardware inventory already resides in the migasfree database, a quick alternative is to ask an AI agent equipped with the migasfree MCP server directly. The assistant will generate and execute the appropriate SQL query in real time, returning the list to you without needing to create formulas.

### Proactive Health Diagnostics

- **Objective**: Proactively detect computers experiencing degradation in physical storage (disk S.M.A.R.T. attributes) before the user suffers data loss or service disruption, automatically notifying technical support.
- **Implementation with migasfree**:
  1. **Diagnostic script**: In **Configuration > Fault definitions**, we create a new definition named `Storage Health`. In the code field, we enter a Python script that audits disk S.M.A.R.T. counters:

     ```python
     import glob
     import subprocess

     # Comprobación S.M.A.R.T. en todos los discos físicos SATA/SAS/NVMe
     disks = sorted(glob.glob('/dev/sd[a-z]') + glob.glob('/dev/nvme[0-9]n[0-9]'))
     for dev in disks:
         try:
             res = subprocess.run(
                 ['smartctl', '-H', dev],
                 capture_output=True,
                 text=True
             )
             output = (res.stdout + res.stderr).upper()
             if res.returncode != 0 or 'FAILED!' in output:
                 print(
                     f"ALERTA CRÍTICA: El disco {dev} reporta fallos S.M.A.R.T. inminentes. "
                     "Acción: Programar sustitución física de la unidad de inmediato."
                 )
         except FileNotFoundError:
             print(
                 "AVISO: smartmontools no está instalado; inclúyelo en un despliegue base "
                 "para habilitar la auditoría S.M.A.R.T."
             )
             break
     ```

  2. **Recipients and scope configuration**: We constrain execution by adding the included attribute `PLT-Linux`. Optionally, we assign the fault to the user profile group `Computer Checker` so that alerts reach the support technicians’ dashboard.
  3. **Silent evaluation and automatic alerting**: On each periodic synchronization, the client runs the test transparently:
     - If everything works correctly (exit code 0 and empty output), no alert is generated.
     - If an anomaly is detected, the script’s printed output is transmitted to the server, where it is logged under **Data > Faults** and increments the web console alert counter in real time.

  > **NOTE:** Unlike formulas (which classify computers by assigning them attributes), **Fault definitions** are designed to notify anomalies proactively. If the test passes, they generate no noise; if it fails, they immediately alert technicians indicating the root cause and suggested corrective action.
  > **TIP:** **Windows equivalence**: to audit storage health on Windows workstations (filtering by `PLT-Windows`), replace `smartctl` with WMI/PowerShell queries such as `Get-PhysicalDisk | Select-Object FriendlyName, HealthStatus` and raise an alert whenever `HealthStatus` is anything other than `Healthy`.

### CPU Power Classification

- **Goal**: Measure each computer’s real CPU power in a fraction of a second (using all its cores) and automatically classify it into four tiers (obsolete, low, medium, or high). That way you can spot which machines urgently need replacing and assign lightweight desktops (such as XFCE or LXDE) only to hardware with tighter specs.
- **Implementation with migasfree**:
  1. **Formula script**: In **Configuration > Formulas**, we create a new formula named `CPU Power (Tier)`. We assign the attribute prefix `CPU` and select the Python interpreter. In the code field, we enter the following script:

     ```python
     import multiprocessing
     import os
     import time

     def worker(iterations):
         count = 0
         for i in range(iterations):
             count += i * i
         return count

     def calculate_cpu_tier():
         cores = os.cpu_count() or 1
         # Ráfaga calibrada ultracorta (~0,05 s) por núcleo
         iters_per_core = 300_000

         start = time.perf_counter()
         with multiprocessing.Pool(processes=cores) as pool:
             pool.map(worker, [iters_per_core] * cores)
         elapsed = time.perf_counter() - start

         if elapsed <= 0:
             return 'UNKNOWN'

         # Puntuación global: operaciones totales / tiempo transcurrido normalizado
         total_ops = iters_per_core * cores
         score = int(total_ops / elapsed / 10_000)

         # Clasificación por nivel de rendimiento
         if score < 2000:
             return 'OBSOLETE'
         elif score < 5000:
             return 'LOW'
         elif score < 12000:
             return 'MEDIUM'
         else:
             return 'HIGH'

     if __name__ == "__main__":
         tier = calculate_cpu_tier()
         print(tier)
     ```

  2. **Evaluation and result**: On the next synchronization, each client will measure the aggregate power of all its cores in an imperceptible fraction of a second and return the resulting value. Migasfree will then assign one of these mutually exclusive attributes:
     - `CPU-OBSOLETE`: Workstations with very old processors or insufficient performance, prioritized for replacement in hardware renewal plans (easy to spot on TDA maps).
     - `CPU-LOW`: Entry-level tier (light office work, kiosks, or thin clients with lightweight desktops such as LXDE or XFCE).
     - `CPU-MEDIUM`: Standard corporate tier capable of running modern desktop environments and productivity suites smoothly.
     - `CPU-HIGH`: High-performance machines for development, local virtualization, or multimedia design.
  3. **Optional wrap-up**: Once the initial fleet census is complete, it is good practice to disable this formula (and re-enable it only occasionally after new purchases) so you do not run the load test on every daily sync.

  > **TIP:** **Practical use in TDA maps**: If you use **TDA** maps (see Chapter 19), filtering the graphs by `CPU` lets you see at a glance whether the computers that fail most often or take longest to synchronize match the oldest processors. On top of that, the `CPU-OBSOLETE` and `CPU-LOW` attributes give you an immediate, objective criterion to justify which workstations should be replaced first.

### Automated Packaging with GitLab CI/CD

- **Objective**: Automate reproducible builds and uploads of corporate packages to multiple migasfree v5 projects (for example, `AZL-22` and `AZL-24`) whenever a new Git version tag is pushed, avoiding manual local builds.
- **Implementation with migasfree**:
  1. **Pipeline definition (`.gitlab-ci.yml`)**: Each package repository declares two stages (`build` and `upload`) triggered only when creating a Git tag via `rules`:

     ```yaml
     # File: .gitlab-ci.yml

     variables:
       _USER: "builduser"
       _PATH: /home/$_USER/$CI_PROJECT_NAME

     stages:
       - build
       - upload

     .build_template: &build_def
       stage: build
       script:
         - useradd -m $_USER
         - mkdir -p $_PATH
         - mv * $_PATH
         - pushd $_PATH
         - su -c "/usr/bin/debuild --no-tgz-check -us -uc" $_USER
         - popd
         - mv /home/$_USER/*.deb .
       artifacts:
         expire_in: 1 day
         paths:
           - ./*.deb
       rules:
         - if: $CI_COMMIT_TAG

     build-job-azlinux22:
       <<: *build_def
       image: registry.acme.com:5000/azlinux22:dev

     upload-job-azlinux22:
       image: registry.acme.com:5000/azlinux22:dev
       stage: upload
       script:
         - |
           for pkg in ./*.deb; do
             MIGASFREE_PACKAGER_PROJECT=AZL-22 migasfree upload -f "$pkg"
           done
       needs:
         - build-job-azlinux22
       rules:
         - if: $CI_COMMIT_TAG

     build-job-azlinux24:
       <<: *build_def
       image: registry.acme.com:5000/azlinux24:dev

     upload-job-azlinux24:
       image: registry.acme.com:5000/azlinux24:dev
       stage: upload
       script:
         - |
           for pkg in ./*.deb; do
             MIGASFREE_PACKAGER_PROJECT=AZL-24 migasfree upload -f "$pkg"
           done
       needs:
         - build-job-azlinux24
       rules:
         - if: $CI_COMMIT_TAG
     ```

  2. **v5 build image (`Dockerfile`)**: The build image starts from the project base distribution and installs Debian packaging tools together with `migasfree-client` v5:

     ```Dockerfile
     # File: Dockerfile (azlinux24:dev)

     FROM ubuntu:noble

     ENV DEBIAN_FRONTEND="noninteractive"
     ENV USER="root"

     RUN apt-get update \
        && apt-get install -y devscripts gcc build-essential debhelper dh-python git \
           ca-certificates python3-pip \
        && pip3 install --break-system-packages --no-cache-dir migasfree-client \
        && rm -rf /var/lib/apt/lists/*
     ```

  > **NOTE:** Configure `MIGASFREE_CLIENT_SERVER`, `MIGASFREE_PACKAGER_USER`, and `MIGASFREE_PACKAGER_PASSWORD` as protected and masked variables under **Settings > CI/CD > Variables** in GitLab (and remember to update the corporate CA in the image if your server uses custom certificates).
  > **TIP:** **Equivalence in RPM (Fedora/RHEL/SUSE) and Windows (WPT) fleets**: the same CI/CD workflow works without changing the upload stage. On RPM distributions, replace `debuild` with `rpmbuild -bb my-package.spec` and upload `~/rpmbuild/RPMS/*/*.rpm` with `migasfree upload -f`; on Windows, package with `wpt build .\my-package\` (Chapter 17) and upload the resulting `.tar.gz` archive to the Windows project’s store.

---

## 8. Technical Glossary

> The beginning of wisdom is to call things by their proper name.
> — Chinese proverb

This glossary gathers the essential technical terminology for migasfree and Software Configuration Management (SCM) used throughout the book; it serves as a quick reference to align concepts across administration, development, and operations.

Alert
: Visual notice or notification log generated by the migasfree server for the administrator to give priority attention to a relevant event, technical fault, or operational drift on one or more fleet computers.

Mapper Algorithm
: Algorithm used by the migasfree TDA module to summarize thousands of computers into a manageable visual map. Instead of showing a giant table, it groups similar machines into nodes according to the criterion or “lens” you choose (errors, age, software) and connects groups that share computers with lines so anomalies jump right out.

Store
: Centralized storage space and repository on the server hosting software packages and their control files (metadata) associated with a project, organized according to their release status.

Scope
: Subset of computers defined within a domain to limit visibility, filtering, and delegated administration scope to specific operators.

Topological Data Analysis
: See TDA.

REST API
: Application Programming Interface based on HTTP and REST principles, exposing migasfree resources and operations in JSON format for external integrations and automation.

APK
: Alpine Package Keeper. Native, lightweight, and high-performance package manager used in Alpine Linux and in the MCS cloning system.

App Paths
: Microsoft Windows registry key where the WPT manager registers the primary application executables to allow clean invocation without polluting the PATH.

APT
: Advanced Package Tool. Standard high-level package manager in Debian and Ubuntu-based GNU/Linux distributions that resolves dependencies and interacts with deb repositories.

Apt-cacher-ng
: Specialized HTTP software package caching proxy server deployed in remote branch offices to save WAN bandwidth.

Attribute
: Specific piece of data or tag (such as `NET-192.168.1.0/24` or `STR-SSD`) generated by a formula when inspecting a computer during synchronization. It is used to classify the fleet and decide which machines receive each deployment or printer.

Audit
: Systematic inspection, traceability, and continuous evaluation procedure regarding software changes, hardware status, and configurations applied across the fleet.

Auto-failover
: Automatic failover mechanism in which a replica node takes over the primary role after an outage. In migasfree v5 it is deliberately disabled in Pgpool-II to prevent *split-brain* scenarios, and the primary is promoted in a controlled way via `POSTGRES_PRIMARY_NODE`.

AZLinux
: Corporate GNU/Linux distribution of the Zaragoza City Council based on Debian/Ubuntu and entirely managed with migasfree to support municipal workstations.

Backpressure
: Containment mechanism (safety brake) through which the `manager` service and Redis hold back and space out incoming synchronizations during computer avalanches or slow database responses, preventing the server from collapsing.

Transactional Backup
: Consistent backup that preserves the exact state of relational databases (PostgreSQL) and in-memory structures (Redis) at a given point in time.

Bootstrap
: Autonomous startup and initial installation process through which the base management tool (such as `windows-package-tool`) is deployed on a clean system so it can download and configure the rest of the suite.

Brownfield
: An existing IT environment or production fleet (machines installed manually or via previous tools) that must be progressively onboarded to migasfree without wiping or disrupting legacy software and configurations, as opposed to a from-scratch (*greenfield*) deployment.

Closed-Loop Control
: Governance principle (*closed-loop governance*) under which the actual state of client workstations is continuously and automatically inspected, reported, and corrected against the target state defined in the server’s policies.

CA
: Certificate Authority. Internal migasfree cryptographic entity responsible for issuing, signing, and revoking X.509 certificates for machines and services.

Deployment Schedule
: Time rule establishing the start date, expiration date, and progressive rollout delay in days for the distributed application of a deployment.

Change
: Planned technical activity that modifies a Software Configuration Item (SCI), generating a new identifiable and traceable version within the change control system.

Tag Category
: Taxonomic grouping used to classify and organize administrative tags (e.g., Sites, Departments, Classrooms, or User Profiles).

CCS
: Change Control System. Set of procedures and tools responsible for tracking, managing, validating, and auditing modifications made to systems and packages over time.

Celery
: Asynchronous task queue framework based on message passing used by migasfree to delegate heavy processing and concurrent synchronization to background workers.

Machine Certificate
: X.509 cryptographic file (`cert.pem` and `key.pem`) that securely and unambiguously binds a client workstation’s identity to the server’s corporate CA.

TLS/SSL Certificate
: Digital server certificate enabling HTTPS communication encryption and authenticating the web server’s FQDN to browsers and clients.

CI/CD
: Continuous Integration / Continuous Delivery. Automation of the packaging cycle: every time you commit a change in Git, an automated process builds the package in a clean environment, validates it, and uploads it to the migasfree server.

Convergence Cycle
: Ordered sequence of steps executed by `migasfree-client` on each synchronization to leave the computer in the state specified by the server: certificate identification (mTLS), data and hardware collection, instruction download, package installation or removal via the local manager (`apt`, `dnf`, `wpt`…), printer configuration, and final result reporting.

CID
: Computer Identifier. Unique, sequential, and immutable integer assigned by the server to a computer’s motherboard upon self-registration.

Attribute Set
: Reusable group combining several attributes (with inclusion and exclusion rules) to define computer profiles—for example, “Linux laptops at the North site not belonging to IT”—allowing sets to be nested within each other while preventing infinite loops.

Package Set
: Logical and versioned grouping of one or more packages within a store, designed to be assigned as a coherent atomic unit to software deployments.

Operational Consoles
: Unified dashboard accessible at `/status` bringing together diagnostic tools, real-time metrics, and stack administration (Portainer, Flower, pgAdmin, RedisInsight).

Declarative Convergence
: Mechanism by which the migasfree client computes discrepancies between the computer’s current state and server directives, executing necessary package manager transactions to reach the target state without manual intervention.

Core
: Central migasfree server microservice (built with Django) managing the data model, business logic, web administration console, and primary REST API.

CUPS
: Common UNIX Printing System. Standard modular print system and server for UNIX and Linux managed by migasfree to automatically deploy and configure print queues.

Datashares
: Shared storage volumes (local or NFS) where packages, software repositories, machine certificates, and server public keys are stored.

dd
: Classic UNIX utility for low-level block-by-block data copying and conversion, used in the MCS cloning engine.

Configuration Drift
: Silent discrepancy that builds up over time between what you think is installed on your computers and their actual state, caused by manual SSH changes, reinstalls, or unrecorded emergency patches.

Deployment
: Declarative directive associating a set of packages from a store with a target group of computers, conditioned by attributes, singularities, or tags.

Base Deployment
: Highest-priority permanent deployment designed to establish the core, immutable operating system configuration across all linked machines.

Permanent Deployment
: Continuous deployment without an expiration date, ensuring assigned software and configurations remain active indefinitely across the fleet.

Temporary Deployment
: Deployment bound to a schedule that automatically expires when its window ends, ideal for temporary migration campaigns or one-off installations.

File Diverts
: Packaging mechanism (*diverts*) allowing a corporate package to override an original OS configuration file without conflicting with the upstream maintainer’s package.

Disaster Recovery
: Planned set of technical procedures and policies aimed at restoring migasfree infrastructure, data, and service operations following a major disaster.

Logical Device
: Abstract representation in migasfree of a physical peripheral (such as printers or scanners), decoupled from the specific computer it is connected to.

Jaccard Distance
: Formula for measuring how similar two computers’ packages or attributes are by looking only at what they **do** have, ignoring what both are missing. It prevents two distinct machines from looking identical simply because neither has the thousands of other packages available in the repository.

DNF
: Dandified YUM. Standard high-level package manager in modern Red Hat-family GNU/Linux distributions (Fedora, RHEL, Rocky Linux, AlmaLinux) for `.rpm` packages.

Domain
: Logical partition of the migasfree database isolating computer management and visibility according to delegated organizational or departmental scopes.

Error
: Syntax error, technical failure, or runtime exception detected during communication or package manager transactions on the client.

Deployment Rollout Delay
: Time dispersion mechanism distributing the actual rollout of a deployment over a span of days, avoiding traffic spikes and WAN saturation.

Computer Status
: Operational status assigned to a machine in the inventory (Assigned, Reserved, Unknown, In Repair, Available, or Decommissioned) governing its synchronization.

Tag
: Administrative label (*tag*) assigned manually or automatically to a computer to classify it or dynamically condition deployment application.

Manufacturer
: Administrative entity cataloging supported commercial hardware and peripheral brands.

Fault
: Anomalous condition, functional issue, or system degradation actively detected on the client after evaluating a *Fault definition* directive.

FileBrowser
: Web tool integrated into the operational consoles to visually browse, inspect, and manage files in migasfree shared storage.

Flower
: Real-time web monitoring console for Celery clusters allowing supervision of asynchronous task statuses, active workers, and execution rates.

Formula
: Executable code (Python or shell script) evaluated on the client workstation to inspect and return a specific hardware, software, or user attribute.

System Formula
: Predefined formula built into the migasfree core to introspect universal hardware and operating system properties.

User Formula
: Custom formula created by administrators to collect data or characteristics specific to the corporate or business environment.

FQDN
: Fully Qualified Domain Name. Canonical, DNS-resolvable hostname of the migasfree server, essential for mTLS certificate validation.

SCM
: Software Configuration Management (SCM). Software engineering discipline identifying, controlling, maintaining integrity, and auditing changes in computer systems throughout their lifecycle.

GitOps
: Way of working in which all configuration files, scripts, and package recipes live in a team-reviewed Git repository, and any change in production goes through that repository instead of editing machines by hand.

GPG
: GNU Privacy Guard. Encryption and digital signature tool used by migasfree to cryptographically sign package repository metadata.

HAProxy
: High-performance load balancer and reverse proxy centralizing inbound traffic, SSL/TLS termination, and routing to stack microservices.

Idempotence
: Fundamental property whereby repeated execution of a configuration operation produces exactly the same system result without cumulative side effects.

Jinja2
: Python text templating engine used by MCS to replace placeholders (such as `{{ hostname }}`) with the real data entered by the technician when cloning a computer.

JWT
: JSON Web Token. Compact open standard supported by migasfree (alongside DRF tokens) for secure user and process authentication and authorization across the REST API.

Lens (TDA)
: Criterion or point of view you choose in the TDA module to sort and group computers on the map depending on what you want to investigate (health and errors, hardware obsolescence, installed software, migrations, or synchronization times).

Release
: Formal action of promoting and placing a specific package version into a software store, making it available for distribution via deployments.

Baseline
: Formal specification (*baseline*) or agreed set of SCI versions serving as a stable, frozen starting point for subsequent development or changes.

Command Whitelist
: Security mechanism built into `migasfree-agent` that restricts remote executions exclusively to the `migasfree` binary without *shell* interpretation.

lshw
: Command-line utility for GNU/Linux generating a detailed hierarchical report on the computer’s physical components and hardware configuration.

lshw-windows-emulator
: Tool emulating the standard JSON output of `lshw` on Microsoft Windows systems, translating WMI/CIM hardware classes to enable homogeneous inventorying.

Manager
: High-performance microservice built with FastAPI responsible for reactive synchronization management, concurrency control, and remote tunnel orchestration.

MCP
: Model Context Protocol. Interoperability protocol enabling AI models and agents to interact securely with migasfree data and APIs.

MCS
: Migasfree Clone System. Lightweight deployment OS based on Alpine Linux designed for master disk image cloning over network (HTTP streaming) or USB drive.

Metadata
: Structured data describing contents, dependencies, version, compatible architectures, and control directives of a package or software item.

MGI
: Migasfree Golden Image. Standardized, reproducible, and declarative golden master system image packaged as a base artifact for unattended cloning with MCS.

migasfree-agent
: Continuous background service establishing secure, mTLS-based reverse WebSocket tunnels with the server, enabling interactive remote support (SSH, VNC, RDP, web terminal).

migasfree-client
: Workstation synchronization engine responsible for negotiating secure mTLS channels, discovering inventory, evaluating directives, and converging state via the package manager.

migasfree-play
: Desktop graphical application (Electron, Vue, and Quasar) providing a corporate self-service app store where users install approved software.

migasfree-swarm
: Command-line orchestration tool to deploy, scale, back up, and manage the migasfree microservice cluster on Docker Swarm.

Device Model
: Technical record in migasfree that defines a specific peripheral along with its PPD drivers and supported configuration options.

mTLS
: Mutual Transport Layer Security (*Mutual TLS*). Cryptographic protocol where both client and server authenticate each other using X.509 certificates.

Tunnel Multiplexing
: Technique used by `migasfree-agent` to carry multiple independent communication channels (control channels, SSH terminals, VNC or RDP sessions) over a single persistent WebSocket connection.

NFS
: Network File System. Distributed file system protocol used in multi-node deployments to share data volumes among all swarm cluster nodes.

Deployment Level
: Package assignment mode in a deployment determining whether installation is mandatory (Admin Level) or on-demand (User Level in migasfree-play).

NSSM
: Non-Sucking Service Manager. Wrapper utility for Windows that runs `migasfree-agent` as a native, resilient operating system service.

Observability
: Ability to monitor in real time both the health of the migasfree server (containers, databases, and queues at `/status`) and the health of the computer fleet (synchronizations, errors, and faults).

OpenAPI
: Standard, interactive specification for documenting and describing RESTful APIs (Swagger), accessible at `/docs/` and from `/status` by clicking **core**.

Overlay
: Customization and script layer merged on top of the base system during MCS ISO image creation.

Pacman
: Package Manager. Native package manager for Arch Linux and derived distributions (such as Manjaro) that combines dependency resolution and binary package handling for `.pkg.tar.zst` packages.

Package
: Standardized archive file (such as `.deb`, `.rpm`, `.pkg.tar.zst`, `.apk`, or `.tar.gz` in WPT) that encapsulates files, control scripts, and metadata ready to be processed by a package manager.

Configuration Package
: Software package (*config package*) specifically intended not to compile binaries, but to apply and version configuration directives, themes, or file diverts.

Orphan Package
: Package hosted in a server store that is not linked to any active deployment.

EFI Partition
: FAT32-formatted disk partition containing bootloader binaries for motherboards with UEFI architecture.

HOME Partition
: Dedicated disk partition (`HOME.raw`) storing users’ personal data and configurations decoupled from the operating system.

SYSTEM Partition
: Primary disk partition (`SYSTEM.raw`) hosting the OS root filesystem and applications in the MCS image structure.

User Profile
: Set of permissions and role restrictions assigned to a user account within the migasfree web management console.

pgAdmin
: Web-based graphical administration and analytics environment for PostgreSQL database servers, integrated into development operational consoles.

Pgpool-II
: Middleware for PostgreSQL that acts as a read query load balancer, connection pooler, automatic replica reattachment manager (*auto-attach*), and declarative primary failover manager.

Platform
: Definition of client operating system distribution and architecture (Debian, Ubuntu, Red Hat, Alpine, Windows) managed by a project.

PMS
: Package Management System. Native OS program (APT, DNF, ZYpper, Pacman, APK, WPT) responsible for resolving dependencies and installing software.

Portainer
: Container management web UI integrated into migasfree operational consoles to monitor resources and inspect live logs.

PostgreSQL
: Advanced transactional relational database management system used by migasfree as its primary structured data storage engine.

PPD
: PostScript Printer Description. Text file describing the capabilities, fonts, and advanced configuration options of a CUPS printer driver.

Deployment Priority
: Numerical conflict-resolution criterion determining which deployment takes precedence when conflicting directives exist for the same package on a given computer.

Project
: Primary organizational entity in migasfree defining the base OS, package stores, encryption keys, and directives for a fleet of workstations.

Packaging Workstation
: Authorized workstation equipped with certificates and signing keys to upload packages to the server via the `migasfree upload` command.

Python-Shell
: Node.js bridge module used in `migasfree-play` to safely run Python calls and commands from the Electron backend.

QEMU
: Hardware machine emulator and virtualizer used to test and validate golden master images and MCS cloning processes in dev environments.

RBAC
: Role-Based Access Control. Profile-based permission system (such as `Reader`, `Packager`, `Domain Admin`, or `Configurator`) so that each technician can only perform the tasks corresponding to their role.

RDP
: Remote Desktop Protocol. Microsoft’s remote desktop protocol, natively supported over `migasfree-agent` secure tunnels on Windows workstations.

Redis
: In-memory data structure store used in the stack as a transactional caching datastore and messaging queue for Celery workers.

RedisInsight
: Interactive visual console for inspecting, memory analysis, and monitoring keys and queues in Redis.

Device Replacement
: Administrative action replacing a faulty physical device with a new one, automatically inheriting its previous assignment and settings.

Computer Replacement
: Procedure whereby a new machine inherits the CID, attributes, history, and deployments of a replaced computer.

Rolling Update
: Zero-downtime rolling update strategy where service replicas are replaced progressively without interrupting platform availability.

RPM
: RPM Package Manager. Standard package format and management system across the Red Hat distribution family (RHEL, Fedora, Rocky Linux).

RPO
: Recovery Point Objective. Metric of the maximum tolerable amount of data loss expressed in elapsed time since the last backup.

RTO
: Recovery Time Objective. Maximum allowable duration to restore full service operations following an outage.

SCI
: Software Configuration Item. Software entity (source code, configuration file, binary, or documentation) subject to SCM control, versioning, and tracking disciplines.

Singularity
: Combined logical expression or boolean formula used to segment and identify groups of computers with high precision.

SMS
: Systems Management System. Platform for managing, inventorying, configuring, and delivering software across a fleet of computers.

SRE
: Site Reliability Engineering. Discipline focused on keeping production services stable, monitored, and highly available.

SSE
: Server-Sent Events. A unidirectional HTTP channel used both in the `/status` dashboard to receive live charts and data without reloading the browser and by `mcp-server` to connect AI assistants.

Swarm
: Docker’s native clustering orchestration mode used by migasfree to coordinate high availability, load balancing, and microservice isolation.

Systemd Timer
: Native system timer used in Linux to schedule automatic `migasfree-client` synchronizations with randomized dispersion (*RandomizedDelaySec*).

TDA
: Topological Data Analysis. Visual migasfree tool that summarizes thousands of computers into an interactive 3D map using the Mapper algorithm, grouping similar machines to spot recurring faults, obsolete hardware, or unmanaged software at a glance.

Telemetry
: Set of performance metrics, usage statistics, status logs, and historical data gathered from each client during each sync session.

Trait
: Final characteristic or attribute consolidated by the server for a specific computer after synchronization; whenever one changes compared to the previous sync, `migasfree-client` triggers the scripts in `events.d/`.

Triad
: Coordinated suite of the three migasfree client components (`migasfree-client`, `migasfree-agent`, and `migasfree-play`), covering configuration convergence, secure remote access, and the user self-service catalog, respectively.

Reverse Tunnel
: Secure communication channel initiated from the client toward port 443 on the server so administrators can access the computer remotely without opening local ports.

Turbo Clone
: High-speed cloning technique in MCS based on direct network streaming of raw disk images through pipeline streams (`wget | dd`).

UUID
: Universally Unique Identifier. 128-bit alphanumeric string used to unambiguously identify a client machine’s motherboard.

Virtualenv
: Isolated Python virtual environment (`venv`) encapsulating dependencies and interpreters independently of the host operating system.

Vitalinux
: Educational operating system of the Autonomous Community of Aragon based on Ubuntu and centrally managed via migasfree to support educational centers.

Wheel
: Standard binary packaging format for Python libraries (`.whl`), used by WPT to deploy dependencies in isolated virtual environments without compiling on the client workstation.

WMI
: Windows Management Instrumentation. Microsoft Windows COM-based management and instrumentation infrastructure allowing inspection of hardware, devices, and OS state, used by `lshw-windows-emulator`.

WPT
: Windows Package Tool. Modular package manager for Microsoft Windows implementing isolated Python virtual environments (`venv`) and `App Paths` registry entries.

YUM
: Yellowdog Updater, Modified. Classic package manager of the Red Hat family for `.rpm` packages, predecessor of DNF and still present in legacy versions of RHEL and CentOS.

ZYpper
: Command-line package manager for SUSE and openSUSE distributions for `.rpm` packages, based on the `libzypp` library and supported in migasfree via `pms-yum`.

---
