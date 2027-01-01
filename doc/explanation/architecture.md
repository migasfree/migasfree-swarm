# Architecture Overview (Explanation)

This document provides a high-level explanation of the Migasfree Swarm infrastructure and its deployment strategies.

## Deployment Scenarios

### 1. Testing Environment Architecture

![cluster-testing](../../doc/cluster-testing.png)

* The environment variable `DATASHARE_FS` should be set to `local`.
* All data is stored in `local volumes` on `node 1`.
* In this context, `datashare` refers to the volume named `migasfree-swarm`.

### 2. Production Environment Architecture

![cluster-production](../../doc/cluster-production.png)

* The Swarm cluster handles both **port 80** and **port 443**; however, only port 443 is shown in the diagram for clarity.
* The environment variable `DATASHARE_FS` should be set to `nfs`.
* Data is stored on an `external NFS volume` outside the Swarm cluster, except for the `database volume` ([PostgreSQL](https://www.postgresql.org/)) and the `datastore volume` ([Redis](https://redis.io/)), which are kept local for better performance.
* In this context, `datashare` refers to the volume named `migasfree-swarm`, which is available on all nodes in the cluster.
* **Multiple network interfaces**: If the node has more than one interface, you must specify the `advertise-addr`, which is the IP address of the network interface connected to the cluster network.

## Component Relationships

The Migasfree Swarm stack consists of several interconnected microservices:

* **Proxy**: HAProxy layer for SSL termination and load balancing.
* **Public**: Nginx serving static files and repository files.
* **Core**: The central Django-based Migasfree management server.
* **Datastore**: Redis for real-time task queueing and state management.
* **Database**: PostgreSQL for persistent data. When `POSTGRES_HOST='pgpool'` (default), **Pgpool-II** provides HA/read-write splitting and **PgBouncer** sits in front of it (`core`/`worker`/`beat` → `pgbouncer` → `pgpool` → `database`) for transaction-level connection pooling.
* **Worker**: Background task processors.
* **Consoles**: Administrative interfaces for database, datastore, and cluster management.
* **MCP Server**: Model Context Protocol bridge for AI-driven management.

## Security Model

Migasfree Swarm is built on a **Zero Trust** foundation:

* **Root-Init, User-Run Pattern**: Services start as `root` to perform system-level initialization (timezones, shared volume symlinks, certificate processing) and then explicitly drop privileges to non-privileged users (consistent UID: 890, such as `www-data` or `node`) for the application runtime.
* **Encrypted Overlays**: All internal cluster traffic moves across encrypted Docker Swarm overlay networks.
* **mTLS Identity**: Client-server communication is protected by Mutual TLS (mTLS) with a cluster-specific Root CA.
* **Network Isolation**: Management consoles are restricted to a specific CIDR (`NETWORK_MNG`) to prevent unauthorized access.
* **Edge & Proxy Hardening (HAProxy & Public Nginx)**:
  * **URI Normalization & ACL Evaluation Order**: `expose-experimental-directives` enables `http-request normalize-uri` (`percent-decode-unreserved`, `path-merge-slashes`, `path-strip-dot`, `path-strip-dotdot full`, `percent-to-uppercase`) and rejects `%2F`/`%5C`/`%00` in paths (`400`) **before** redirects, rate limits, ACLs, and denies. IP/network restrictions (`NETWORK_MNG`, `NETWORK_MCP`) run **before** legacy `replace-path` and mTLS allow rules (keeping `!url_tunnel_register` exempted so managed agents outside `NETWORK_MNG` can still register). WebSocket routing to `mf_core` requires both `Connection: upgrade` and `Upgrade: websocket`.
  * **Rate Limiting**: `per_ip_and_url_rates` tracks `base32+src` (`len 20`) instead of `url32+src` to prevent hash collisions across paths.
  * **TLS & Origin Hygiene**: `PORT_HTTPS` is parsed as an integer; `mkpasswd --stdin` avoids leaking the proxy secret in `argv`; `cors.lua` anchors origin patterns at both start and end; `X-Forwarded-Proto` is set dynamically from `ssl_fc` in both frontend and `mf_core`; global `ssl-server-verify none` is removed; CORS and `CSRF_TRUSTED_ORIGINS` allow `https://` origins only; mTLS exemption regexes strictly match numeric IDs (`[0-9]+`).
  * **Public Asset Sandbox (`mf_public`)**: Responses include `X-Content-Type-Options: nosniff`, and active content (`.svg`, `.svgz`, `.html`, `.htm`, `.xhtml`, `.xml`, `.xsl`) receives `Content-Security-Policy: sandbox`. Nginx `/src` uses `Access-Control-Allow-Origin: *` without `Access-Control-Allow-Credentials`.
  * **Core & Manager Hardening**: `core`'s `console` and `migasfree` loggers default to `INFO`; `BROKER_URL` URL-encodes secrets with `quote()`; `MIGASFREE_TMP_DIR` is isolated at `/var/lib/migasfree-backend/tmp` (`www-data`, `700`). In `manager`, `register_agent()` pins `client_cn` on re-registration, `service_websocket()` allowlists relay hosts from Redis `tunnel:*` (no raw `server_ip` fallback) and clears `username` for non-SSH sessions, `revoke_*_cert()` enforces strict path containment, certificate passwords flow via `CERT_PASSWORD` / OpenSSL `env:PASSWORD`, and MGI routers enforce `verify=True`, path containment, and `get_current_superuser`.
* **Least Privilege**: Services like the MCP bridge use dedicated Read-Only database profiles and rigorous SQL validation.

## Infrastructure Standardization

To ensure consistency and maintainability across the entire stack, Migasfree Swarm uses a shared infrastructure library:

* **Infrastructure Library (`common.sh`)**: Every service image includes a standardized `/usr/bin/common.sh` script that provides helpers for:
  * **Initialization**: `set_tz` for timezone synchronization and `start_message` for deployment auditing.
  * **Healthchecks**: Unified `check_http`, `check_tcp`, and `check_celery_worker` implementations.
  * **Connectivity**: `wait_for_service` to manage startup dependencies.
  * **Secrets Management**: `load_secret` for secure retrieval of credentials from Docker Secrets.
* **Standardized Entrypoints**: All Docker entrypoints follow a common pattern that sources the infrastructure library, ensuring predictable behavior and easier troubleshooting.
