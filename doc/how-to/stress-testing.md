# Sync Stress Testing (How-to)

Run lightweight HTTP ramp-up synchronization stress tests against a Migasfree Swarm server using `test/stress_sync.py`.

The script runs sharded async HTTP virtual clients across `min(N, os.cpu_count())` worker processes (each with its own `asyncio` event loop, `httpx.AsyncClient` pool, and local `jwcrypto` RSA context) and distinguishes between:

* **`SATURATION`**: The Manager saturation gate triggered (`current.saturated == True` in `/manager/v1/private/metrics/json`).
* **`RATE_LIMIT_429`**: A per-IP rate limit (HAProxy `RATE_LIMIT` or Django DRF `AnonRateThrottle`) returned HTTP 429 while the Manager itself remained healthy.
* **`BLOCKED_429_UNKNOWN`**: HTTP 429 was detected, but `metrics/json` could not be reached to classify the cause.

> [!NOTE]
> All virtual clients share the load generator's source IP, so high concurrency can hit per-IP rate limits (`RATE_LIMIT_429`) — for example DRF `"anon": "600/minute"` or HAProxy `RATE_LIMIT`. If you need distinct source IPs or full real-client behavior, use a separate Docker-based test setup.

## Prerequisites

* **Python 3.8+** with `httpx` and `jwcrypto`:

  ```bash
  pip install httpx jwcrypto
  ```

* No Docker daemon or client image is required.

## 1. Server-Side Preparation

* **`NETWORK_MNG`**: HAProxy denies access (`403`) to `/manager/v1/private/metrics/json` unless the source IP is listed in `NETWORK_MNG` (see [Configuration Variables](../reference/env-variables.md)). Add the host IP running `stress_sync.py` to `NETWORK_MNG` in `stack.conf` and redeploy the proxy if you want the script to separate `SATURATION` from `RATE_LIMIT_429`.
* **mTLS (`MTLS = 'True'`)**: Copy an administrator client certificate and private key (PEM) (see [Certificate Management](../reference/certificates.md)). The script reuses them for both `metrics/json` polling and `/api/v1/safe/` requests via the admin role allowed by HAProxy.
* **DNS resolution**: Ensure the server `<FQDN>` resolves from the host running the script (DNS or `/etc/hosts`).

## 2. Validate with `--dry-run`

Verify that the metrics and availability endpoints are reachable before generating load:

```bash
python3 test/stress_sync.py \
  --fqdn <FQDN> \
  --ca-cert /path/to/ca.crt \
  --dry-run
```

If `MTLS = 'True'`, also pass `--admin-cert /path/to/admin.crt --admin-key /path/to/admin.key`.

## 3. Run the Stress Test and Export Reports

```bash
python3 test/stress_sync.py \
  --fqdn <FQDN> \
  --project acme \
  --ca-cert /path/to/ca.crt \
  --steps 5,10,20,40,60,80 \
  --step-duration 30
```

With `MTLS = 'True'`:

```bash
python3 test/stress_sync.py \
  --fqdn <FQDN> \
  --project acme \
  --ca-cert /path/to/ca.crt \
  --admin-cert /path/to/admin.crt \
  --admin-key /path/to/admin.key \
  --steps 5,10,20,40,60,80 \
  --step-duration 30
```

By default, both `stress-report-<timestamp>.json` and `stress-report-<timestamp>.md` are written to `./stress-reports`.

### Useful Options

* `--step-duration`: Keep above `METRICS_RECORDING_INTERVAL` (default `15s`) so the Manager refreshes metrics during each step.
* `--think-time`: Seconds each virtual client sleeps between consecutive sync runs (default `0.2s`).
* `--admin-cert` / `--admin-key`: Admin mTLS certificate and key (PEM) reused for `metrics/json` and `/api/v1/safe/` when `MTLS = 'True'`.
* `--insecure`: Disables TLS certificate verification.
* `--no-availability-check`: Skips calling `/availability/` before each sync attempt.
* `--continue-on-block`: Continues through all remaining steps instead of stopping at the first detected block.
* `--debug`: Prints sample errors even for steps classified as `OK`.
* `--report-dir <DIR>`: Directory for both `stress-report-<timestamp>.json` and `.md` (default: `./stress-reports`).
* `--output-json <PATH>` / `--output-md <PATH>`: Write the JSON and/or Markdown reports to explicit file paths.

Run `python3 test/stress_sync.py --help` to see all available flags.

## 4. Reviewing & Sharing Reports

The generated `.json` (`schema_version: 1`) includes:

* Load generator metadata (`cpu_count`, Python, platform, HTTP worker count, whether mTLS admin cert was used).
* Server baseline, configured `limits`, `is_pgpool`, and `cluster_nodes`.
* Per-step results with status breakdown, `avail_*`, latency percentiles (`p50`, `p95`, `p99`, `avg`, `max`), `core_cpu`, `db_cpu`, `db_latency`, `queued`, `delta_attempts`, sample errors, and raw metric `snapshots`.
* **Pgpool & Database metrics** (when `is_pgpool` is enabled): `pgpool_cpu`, `pgpool_pools` slot utilization (`active`/`connected`/`total`), normalized `conns/sync`, `selects_per_sync`, `writes_per_sync`, and run-wide `summary.pgpool_overall`.
* **Load generator CPU** (`generator.cpu_seconds`, `cpu_pct`, `busy_cores`) to distinguish generator bottlenecks from server bottlenecks.
* Per-endpoint latency breakdown (`/api/v1/safe/...` and `availability`).
* **Automatic throughput plateau detection** (`summary.throughput_plateau`) and diagnostic summary notes.

Notes on HTTP behavior:

* Sync POST requests use a fixed `15s` timeout (`10s` for `/availability/`). Client registration automatically retries transient HTTP errors (`_post_with_retry`, up to 3 attempts).
* If a step fails or the run is interrupted, a partial report (`"interrupted": true`) is still written with all completed steps.

The companion `.md` summarizes the same run in tables (including `Pgpool & Database Metrics` and endpoints sorted by peak `p95`) for quick review by an administrator, an AI assistant, or the Migasfree developers. Certificate paths and contents (`--admin-cert`, `--admin-key`, `--ca-cert`) are never written to the reports.

> [!WARNING]
> Each virtual client registers as a computer on the target Migasfree server using a deterministic UUID derived from `FQDN` and the client name (`migasfree-stress-client-XXX`). Avoid running this test against production servers without planning to remove the created test computers.
