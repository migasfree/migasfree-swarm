# Sync Stress Testing (How-to)

Run ramp-up synchronization stress tests against a Migasfree Swarm server using real Docker client containers (`test/stress_sync.py`).

The script gradually increases concurrent `migasfree sync` clients and distinguishes between:

* **`SATURATION`**: The Manager saturation gate triggered (`current.saturated == True` in `/manager/v1/private/metrics/json`).
* **`RATE_LIMIT_429`**: A per-IP rate limit (HAProxy `RATE_LIMIT` or Django DRF `AnonRateThrottle`) returned HTTP 429 while the Manager itself remained healthy.
* **`BLOCKED_429_UNKNOWN`**: HTTP 429 was detected, but `metrics/json` could not be reached to classify the cause.

> [!NOTE]
> Running the load generator from a **separate host** is recommended so that each container can use its own LAN IP via `ipvlan` or `macvlan` instead of sharing the host NAT address and hitting per-IP rate limits.

## Prerequisites (Load Generator Host)

* **Docker** installed and accessible by your user (in the `docker` group or `root`).
* **Python 3.8+** with the required packages:

  ```bash
  pip install docker httpx
  ```

* **Layer-2 connectivity** to the LAN where the Migasfree server is reachable (required when using `--ip-parent`).

## 1. Prepare the Client Image

Do **not** use `test/client5/run.sh` on a standalone remote host, because it calls `get_swarm_context` from `test/lib_client.sh`, which expects `/stack` and `/mnt/cluster` to exist.

Choose one of the following options to make `migasfree/client:<version>` (currently `5.0-beta` in `test/client5/VERSION`) available on the load generator host:

### Option A: Build on the Load Generator Host

1. Copy `test/client5/` from the repository to the remote host.
2. Copy the server CA certificate (`/mnt/cluster/certificates/<STACK>/ca/ca.crt` or from the shared Docker volume) to `client5/defaults/usr/share/ca-certificates/ca.crt`.
3. Build the image:

   ```bash
   cd client5
   docker build -t migasfree/client:$(cat VERSION) .
   ```

### Option B: Export from the Server Host

```bash
# On the server host (where the image is already built)
docker save migasfree/client:5.0-beta | gzip > /var/tmp/migasfree-client-5.0-beta.tar.gz

# On the load generator host
docker load -i /var/tmp/migasfree-client-5.0-beta.tar.gz
```

## 2. Copy the Script

Copy `test/stress_sync.py` to the load generator host.

If you do not copy `test/client5/VERSION` alongside it (preserving the `test/` layout), pass `--image migasfree/client:<version>` explicitly when running the script.

## 3. Server-Side Preparation

* **`NETWORK_MNG`**: HAProxy denies access (`403`) to `/manager/v1/private/metrics/json` unless the source IP is listed in `NETWORK_MNG` (see [Configuration Variables](../reference/env-variables.md)). Add the load generator host IP to `NETWORK_MNG` in `stack.conf` and redeploy the proxy if you want the script to separate `SATURATION` from `RATE_LIMIT_429`.
* **mTLS (`MTLS = 'True'`)**: Generate or copy an administrator client certificate and private key (PEM) for polling `metrics/json` (see [Certificate Management](../reference/certificates.md)).
* **DNS resolution**: If the server FQDN does not resolve via DNS on the load generator host, add it to `/etc/hosts` on that host (for `httpx` metrics polling) and pass `--add-host <FQDN>:<SERVER_IP>` to the script (for client containers).

## 4. Validate with `--dry-run`

Verify that the local Docker image exists and that both the metrics and availability endpoints are reachable before starting containers:

```bash
python3 stress_sync.py \
  --fqdn <FQDN> \
  --ca-cert /path/to/ca.crt \
  --dry-run
```

If `MTLS = 'True'`, also pass `--admin-cert /path/to/admin.crt --admin-key /path/to/admin.key`.

## 5. Run the Stress Test

Use `--ip-parent` so the script creates a temporary `ipvlan` (or `macvlan`) network and assigns a dedicated LAN IP to each client container:

```bash
python3 stress_sync.py \
  --fqdn <FQDN> \
  --project acme \
  --ca-cert /path/to/ca.crt \
  --add-host <FQDN>:<SERVER_IP> \
  --ip-driver ipvlan \
  --ip-parent eth0 \
  --ip-subnet 192.168.1.0/24 \
  --ip-gateway 192.168.1.1 \
  --ip-range 192.168.1.128/25 \
  --steps 5,10,20,40,60,80,100 \
  --step-duration 30 \
  --warmup
```

### Useful Options

* `--ip-driver ipvlan|macvlan`: `ipvlan` (default) works well on VMs and Wi-Fi interfaces; use `macvlan` if you need unique MAC addresses per container.
* `--ip-range`: Sub-CIDR pool reserved for containers to prevent IP conflicts on the LAN.
* `--warmup`: Runs one staggered initial sync per container (default `--warmup-concurrency 3`) to separate first-time computer registration from steady-state sync load.
* `--step-duration`: Keep above `METRICS_RECORDING_INTERVAL` (default `15s`) so the Manager refreshes metrics during each step.
* `--admin-cert` / `--admin-key`: Required for `metrics/json` polling when `MTLS = 'True'`.
* `--insecure`: Disables TLS certificate verification for `httpx` polling only (client containers still validate against the `ca.crt` baked into the image).
* `--no-verify-hostname`: Sets `MIGASFREE_CLIENT_VERIFY_HOSTNAME=False` inside client containers (workaround for `migasfree-client` raising `Cannot set verify_mode to CERT_NONE when check_hostname is enabled` before mTLS certificates are installed).
* `--full-client`: Keeps `MIGASFREE_CLIENT_UPLOAD_HARDWARE`, `MIGASFREE_CLIENT_MANAGE_DEVICES`, and `MIGASFREE_CLIENT_AUTO_UPDATE_PACKAGES` enabled (they default to `False` to lower CPU overhead on the load generator).
* `--mode http`: Runs lightweight sharded async HTTP clients across `min(N, os.cpu_count())` worker processes (each with its own `asyncio` event loop, `httpx.AsyncClient` pool, and local `jwcrypto` RSA context — no Docker containers, IPC pickling, or `lshw`/`apt`/script evaluation) to push server load higher from a single host. Install `jwcrypto` (`pip install jwcrypto`) on the load generator when using this mode.

### Lightweight HTTP Mode Example

To stress the server itself without hitting load-generator CPU limits from running dozens of real `migasfree-client` processes:

```bash
python3 stress_sync.py \
  --mode http \
  --fqdn <FQDN> \
  --project acme \
  --ca-cert /path/to/ca.crt \
  --steps 10,25,50,100 \
  --step-duration 30
```

> [!NOTE]
> In `--mode http`, all requests share the load generator's source IP, so high concurrency can hit per-IP rate limits (`RATE_LIMIT_429`). When `MTLS = 'True'`, Docker mode is recommended because each container fetches its own computer certificate.

* `--continue-on-block`: Continues through all remaining steps instead of stopping at the first detected block.
* `--debug`: Sets `MIGASFREE_CLIENT_DEBUG=True` inside client containers and prints sample errors.

Run `python3 stress_sync.py --help` to see all available flags.

## 6. Cleanup

By default, the script removes all stress-test containers and the auto-created `migasfree-stress-ipnet` network when it exits.

If you passed `--keep-containers` (or a run was interrupted abruptly), clean up afterwards with:

```bash
python3 stress_sync.py --cleanup-only
```

> [!WARNING]
> Each test container registers as a computer on the target Migasfree server using a deterministic UUID derived from `FQDN` and the container name. Avoid running this test against production servers without planning to remove the created test computers.
