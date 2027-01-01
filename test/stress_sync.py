#!/usr/bin/env python3
"""Lightweight HTTP ramp-up stress test for Migasfree synchronization.

Runs sharded async HTTP virtual clients across ``min(N, os.cpu_count())`` worker
processes (each with its own ``asyncio`` event loop, ``httpx.AsyncClient`` pool,
and local ``jwcrypto`` RSA context) to determine how many parallel syncs a
Migasfree Swarm server handles before either:
  - ``SATURATION``: Manager saturation gate triggers (``current.saturated == True``
    in ``/manager/v1/private/metrics/json`` and ``/availability/`` returns HTTP 429).
  - ``RATE_LIMIT_429``: A per-IP rate limit (HAProxy ``RATE_LIMIT`` or Django DRF
    ``AnonRateThrottle``) triggers HTTP 429 while the Manager itself is still
    healthy (``current.saturated == False``).
  - ``BLOCKED_429_UNKNOWN``: HTTP 429 was detected, but ``metrics/json`` could not
    be reached to classify the cause.

When ``MTLS=True`` on the server, pass ``--admin-cert`` and ``--admin-key`` so
the script authenticates both ``metrics/json`` polling and ``/api/v1/safe/`` sync
requests using the admin role allowed by HAProxy.

Note on per-IP rate limits:
  All virtual clients share the load generator's source IP, so high concurrency
  will hit per-IP limits (HAProxy ``RATE_LIMIT`` and DRF ``anon`` throttle).
  For multi-IP or real-client testing, use a separate Docker-based script.
"""

from __future__ import annotations

import argparse
import asyncio
import functools
import json
import os
import platform
import resource
import signal
import sys
import time
import uuid
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

CLIENT_NAME_PREFIX = "migasfree-stress-client-"
REPORT_SCHEMA_VERSION = 1

_executor: ThreadPoolExecutor | None = None
_worker_crypto_ctx: HttpCryptoContext | None = None


async def run_in_thread(func: Any, *args: Any, **kwargs: Any) -> Any:
    """Run a blocking call in the dedicated thread pool (or default executor as fallback)."""
    if _executor is not None:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(_executor, functools.partial(func, *args, **kwargs))
    if hasattr(asyncio, "to_thread"):
        return await asyncio.to_thread(func, *args, **kwargs)
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, functools.partial(func, *args, **kwargs))


@dataclass
class MetricSnapshot:
    ts: float
    saturated: bool
    core_cpu: float
    db_latency: float
    db_cpu: float
    queued: int
    attempts: int
    limits: dict[str, Any] = field(default_factory=dict)
    is_pgpool: bool = False
    cluster_nodes: list[Any] = field(default_factory=list)
    pgpool_cpu: float = 0.0
    pgpool_slots_total: int = 0
    pgpool_slots_active: int = 0
    pgpool_slots_connected: int = 0
    pgpool_backend_cached: int = 0
    pgpool_client_connections: int = 0
    select_cnt: int = 0
    write_cnt: int = 0
    error_cnt: int = 0


@dataclass
class StepResult:
    concurrency: int
    ok_syncs: int
    http_429_syncs: int
    http_5xx_syncs: int
    other_err_syncs: int
    avail_200: int
    avail_429: int
    avail_other: int
    avg_latency: float
    max_latency: float
    max_core_cpu: float
    max_db_latency: float
    max_queued: int
    ever_saturated: bool
    outcome: str
    elapsed_seconds: float = 0.0
    sample_error: str | None = None
    p50_latency: float = 0.0
    p95_latency: float = 0.0
    p99_latency: float = 0.0
    avg_core_cpu: float = 0.0
    avg_db_cpu: float = 0.0
    max_db_cpu: float = 0.0
    avg_db_latency: float = 0.0
    delta_attempts: int = 0
    metrics_samples: int = 0
    avg_pgpool_cpu: float = 0.0
    max_pgpool_cpu: float = 0.0
    pgpool_slots_total: int = 0
    max_pgpool_active: int = 0
    max_pgpool_connected: int = 0
    max_pgpool_backend_cached: int = 0
    delta_client_connections: int = 0
    delta_selects: int = 0
    delta_writes: int = 0
    delta_db_errors: int = 0
    gen_cpu_seconds: float = 0.0
    gen_cpu_pct: float = 0.0
    status_counts: dict[str, int] = field(default_factory=dict)
    endpoint_latencies: dict[str, dict[str, float]] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    snapshots: list[MetricSnapshot] = field(default_factory=list)


@dataclass
class HttpCryptoContext:
    project: str
    server_pub_pem: str
    client_priv_pem: str
    server_pub_jwk: Any
    client_priv_jwk: Any
    server_pub_kid: str
    client_priv_kid: str
    jwe_mod: Any
    jws_mod: Any


@dataclass
class HttpClientState:
    index: int
    name: str
    uuid: str
    ip_address: str
    computer_id: int


def _percentile(sorted_values: list[float], pct: float) -> float:
    if not sorted_values:
        return 0.0
    if len(sorted_values) == 1:
        return sorted_values[0]
    rank = (pct / 100.0) * (len(sorted_values) - 1)
    lower = int(rank)
    upper = min(lower + 1, len(sorted_values) - 1)
    weight = rank - lower
    return sorted_values[lower] * (1.0 - weight) + sorted_values[upper] * weight


def _summarize_latencies(values: list[float]) -> dict[str, float]:
    if not values:
        return {"count": 0, "avg": 0.0, "p50": 0.0, "p95": 0.0, "p99": 0.0, "max": 0.0}
    ordered = sorted(values)
    return {
        "count": len(ordered),
        "avg": round(sum(ordered) / len(ordered), 4),
        "p50": round(_percentile(ordered, 50.0), 4),
        "p95": round(_percentile(ordered, 95.0), 4),
        "p99": round(_percentile(ordered, 99.0), 4),
        "max": round(ordered[-1], 4),
    }


def _snapshot_from_payload(payload: dict[str, Any]) -> MetricSnapshot:
    current = payload.get("current", {})
    cluster_nodes = current.get("cluster_nodes", [])
    if not isinstance(cluster_nodes, list):
        cluster_nodes = []
    pools = current.get("pgpool_pools", {})
    if not isinstance(pools, dict):
        pools = {}
    select_cnt = sum(int(n.get("select_cnt", 0) or 0) for n in cluster_nodes if isinstance(n, dict))
    write_cnt = sum(int(n.get("write_cnt", 0) or 0) for n in cluster_nodes if isinstance(n, dict))
    error_cnt = sum(int(n.get("error_cnt", 0) or 0) for n in cluster_nodes if isinstance(n, dict))
    return MetricSnapshot(
        ts=float(current.get("ts", time.time())),
        saturated=bool(current.get("saturated", False)),
        core_cpu=float(current.get("core_cpu", 0.0)),
        db_latency=float(current.get("db_latency", 0.0)),
        db_cpu=float(current.get("db_cpu", 0.0)),
        queued=int(current.get("queued", 0)),
        attempts=int(current.get("attempts", 0)),
        limits=payload.get("limits", {}) if isinstance(payload.get("limits"), dict) else {},
        is_pgpool=bool(current.get("is_pgpool", False)),
        cluster_nodes=cluster_nodes,
        pgpool_cpu=float(current.get("pgpool_cpu", 0.0)),
        pgpool_slots_total=int(pools.get("total", 0) or 0),
        pgpool_slots_active=int(pools.get("active", 0) or 0),
        pgpool_slots_connected=int(pools.get("connected", 0) or 0),
        pgpool_backend_cached=int(pools.get("backend_cached", 0) or 0),
        pgpool_client_connections=int(pools.get("client_connections", 0) or 0),
        select_cnt=select_cnt,
        write_cnt=write_cnt,
        error_cnt=error_cnt,
    )


def parse_steps(raw: str) -> list[int]:
    steps: list[int] = []
    for part in raw.split(","):
        value = part.strip()
        if not value:
            continue
        num = int(value)
        if num <= 0:
            raise argparse.ArgumentTypeError(f"Concurrency step must be > 0, got {num}")
        steps.append(num)
    if not steps:
        raise argparse.ArgumentTypeError("At least one concurrency step is required")
    return sorted(set(steps))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Lightweight HTTP ramp-up sync stress test for Migasfree Swarm.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--fqdn",
        default=os.environ.get("FQDN", ""),
        help="Target Migasfree server FQDN (or set FQDN env var).",
    )
    parser.add_argument(
        "--project",
        default=os.environ.get("MIGASFREE_CLIENT_PROJECT", "acme"),
        help="Project name used to fetch keys and register virtual clients.",
    )
    parser.add_argument(
        "--protocol",
        choices=("http", "https"),
        default="https",
        help="Protocol used for target URLs.",
    )
    parser.add_argument(
        "--steps",
        type=parse_steps,
        default=parse_steps("5,10,20,40,60,80,100"),
        help="Comma-separated concurrency levels to test in ascending order.",
    )
    parser.add_argument(
        "--step-duration",
        type=int,
        default=30,
        help="Duration in seconds of each step (keep > METRICS_RECORDING_INTERVAL, default 15s).",
    )
    parser.add_argument(
        "--think-time",
        type=float,
        default=0.2,
        help="Seconds each virtual client sleeps between consecutive sync runs.",
    )
    parser.add_argument(
        "--metrics-url",
        default=None,
        help="Override Manager metrics JSON URL (default: <protocol>://<fqdn>/manager/v1/private/metrics/json).",
    )
    parser.add_argument(
        "--availability-url",
        default=None,
        help=(
            "Override Manager availability URL "
            "(default: <protocol>://<fqdn>/manager/v1/public/synchronizations/availability/)."
        ),
    )
    parser.add_argument(
        "--ca-cert",
        default=None,
        help="Path to CA certificate file for HTTPS verification.",
    )
    parser.add_argument(
        "--insecure",
        action="store_true",
        help="Disable TLS certificate verification.",
    )
    parser.add_argument(
        "--admin-cert",
        default=None,
        help="Optional admin mTLS client certificate (PEM) for metrics/json and /api/v1/safe/ when MTLS=true.",
    )
    parser.add_argument(
        "--admin-key",
        default=None,
        help="Optional admin mTLS client private key (PEM) for metrics/json and /api/v1/safe/ when MTLS=true.",
    )
    parser.add_argument(
        "--poll-interval",
        type=float,
        default=3.0,
        help="Seconds between metrics polls during each step.",
    )
    parser.add_argument(
        "--no-availability-check",
        action="store_true",
        help="Skip calling /availability/ before each sync attempt.",
    )
    parser.add_argument(
        "--continue-on-block",
        action="store_true",
        help="Run all steps instead of stopping at the first detected block.",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Print sample errors even for steps classified as OK.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate dependencies and endpoints and print the plan without running load.",
    )
    parser.add_argument(
        "--report-dir",
        default="./stress-reports",
        help="Directory where both stress-report-<timestamp>.json and .md will be written.",
    )
    parser.add_argument(
        "--output-json",
        default=None,
        help="Path to write a structured JSON report (overrides --report-dir for JSON).",
    )
    parser.add_argument(
        "--output-md",
        default=None,
        help="Path to write a Markdown summary report (overrides --report-dir for Markdown).",
    )
    return parser


async def poll_manager(
    metrics_client: httpx.AsyncClient,
    metrics_url: str,
    interval: float,
    stop_event: asyncio.Event,
    snapshots: list[MetricSnapshot],
) -> None:
    """Poll Manager metrics/json to track saturation without adding synthetic sync attempts."""
    while not stop_event.is_set():
        try:
            mr = await metrics_client.get(metrics_url, timeout=5.0)
            if mr.status_code == 200:
                snapshots.append(_snapshot_from_payload(mr.json()))
        except (httpx.HTTPError, ValueError):
            pass

        try:
            await asyncio.wait_for(stop_event.wait(), timeout=interval)
        except asyncio.TimeoutError:
            continue


def classify_outcome(
    ever_saturated: bool,
    metrics_seen: bool,
    http_429_syncs: int,
    avail_429: int,
) -> str:
    if ever_saturated:
        return "SATURATION"
    if http_429_syncs > 0 or avail_429 > 0:
        return "RATE_LIMIT_429" if metrics_seen else "BLOCKED_429_UNKNOWN"
    return "OK"


def _compute_counter_delta(values: list[int]) -> int:
    """Sum positive increments across counter samples, handling periodic resets."""
    if len(values) < 2:
        return 0
    total = 0
    prev = values[0]
    for curr in values[1:]:
        total += (curr - prev) if curr >= prev else curr
        prev = curr
    return total


def _compute_delta_attempts(snapshots: list[MetricSnapshot]) -> int:
    """Sum sync attempts across snapshots, handling periodic Manager counter resets."""
    return _compute_counter_delta([s.attempts for s in snapshots])


def _build_step_result(
    concurrency: int,
    stats: Counter,
    avail_stats: Counter,
    latencies: list[float],
    snapshots: list[MetricSnapshot],
    errors: list[str],
    elapsed_seconds: float,
    endpoint_raw_latencies: dict[str, list[float]] | None = None,
    gen_cpu_seconds: float = 0.0,
) -> StepResult:
    metrics_seen = bool(snapshots)
    ever_saturated = any(s.saturated for s in snapshots)
    max_core_cpu = max((s.core_cpu for s in snapshots), default=0.0)
    avg_core_cpu = (sum(s.core_cpu for s in snapshots) / len(snapshots)) if snapshots else 0.0
    max_db_cpu = max((s.db_cpu for s in snapshots), default=0.0)
    avg_db_cpu = (sum(s.db_cpu for s in snapshots) / len(snapshots)) if snapshots else 0.0
    max_db_latency = max((s.db_latency for s in snapshots), default=0.0)
    avg_db_latency = (sum(s.db_latency for s in snapshots) / len(snapshots)) if snapshots else 0.0
    max_queued = max((s.queued for s in snapshots), default=0)
    delta_attempts = _compute_delta_attempts(snapshots)
    max_pgpool_cpu = max((s.pgpool_cpu for s in snapshots), default=0.0)
    avg_pgpool_cpu = (sum(s.pgpool_cpu for s in snapshots) / len(snapshots)) if snapshots else 0.0
    pgpool_slots_total = max((s.pgpool_slots_total for s in snapshots), default=0)
    max_pgpool_active = max((s.pgpool_slots_active for s in snapshots), default=0)
    max_pgpool_connected = max((s.pgpool_slots_connected for s in snapshots), default=0)
    max_pgpool_backend_cached = max((s.pgpool_backend_cached for s in snapshots), default=0)
    delta_client_connections = _compute_counter_delta([s.pgpool_client_connections for s in snapshots])
    delta_selects = _compute_counter_delta([s.select_cnt for s in snapshots])
    delta_writes = _compute_counter_delta([s.write_cnt for s in snapshots])
    delta_db_errors = _compute_counter_delta([s.error_cnt for s in snapshots])
    cpu_count = max(1, os.cpu_count() or 1)
    gen_cpu_pct = ((gen_cpu_seconds / (elapsed_seconds * cpu_count)) * 100.0) if elapsed_seconds > 0 else 0.0

    lat_summary = _summarize_latencies(latencies)
    endpoint_summary: dict[str, dict[str, float]] = {}
    if endpoint_raw_latencies:
        for path, vals in endpoint_raw_latencies.items():
            endpoint_summary[path] = _summarize_latencies(vals)

    avail_200 = avail_stats[200]
    avail_429 = avail_stats[429]
    avail_other = sum(v for k, v in avail_stats.items() if k not in (200, 429))

    ok_syncs = stats["ok"]
    http_429_syncs = stats["http_429"]
    http_5xx_syncs = stats["http_5xx"]
    other_err_syncs = sum(v for k, v in stats.items() if k not in ("ok", "http_429", "http_5xx"))

    outcome = classify_outcome(ever_saturated, metrics_seen, http_429_syncs, avail_429)

    return StepResult(
        concurrency=concurrency,
        ok_syncs=ok_syncs,
        http_429_syncs=http_429_syncs,
        http_5xx_syncs=http_5xx_syncs,
        other_err_syncs=other_err_syncs,
        avail_200=avail_200,
        avail_429=avail_429,
        avail_other=avail_other,
        avg_latency=lat_summary["avg"],
        max_latency=lat_summary["max"],
        max_core_cpu=max_core_cpu,
        max_db_latency=max_db_latency,
        max_queued=max_queued,
        ever_saturated=ever_saturated,
        outcome=outcome,
        elapsed_seconds=elapsed_seconds,
        sample_error=errors[0] if errors else None,
        p50_latency=lat_summary["p50"],
        p95_latency=lat_summary["p95"],
        p99_latency=lat_summary["p99"],
        avg_core_cpu=avg_core_cpu,
        avg_db_cpu=avg_db_cpu,
        max_db_cpu=max_db_cpu,
        avg_db_latency=avg_db_latency,
        delta_attempts=delta_attempts,
        metrics_samples=len(snapshots),
        avg_pgpool_cpu=avg_pgpool_cpu,
        max_pgpool_cpu=max_pgpool_cpu,
        pgpool_slots_total=pgpool_slots_total,
        max_pgpool_active=max_pgpool_active,
        max_pgpool_connected=max_pgpool_connected,
        max_pgpool_backend_cached=max_pgpool_backend_cached,
        delta_client_connections=delta_client_connections,
        delta_selects=delta_selects,
        delta_writes=delta_writes,
        delta_db_errors=delta_db_errors,
        gen_cpu_seconds=gen_cpu_seconds,
        gen_cpu_pct=gen_cpu_pct,
        status_counts={str(k): int(v) for k, v in stats.items()},
        endpoint_latencies=endpoint_summary,
        errors=errors[:5],
        snapshots=snapshots,
    )


def _load_jwcrypto() -> tuple[Any, Any, Any]:
    try:
        from jwcrypto import jwe, jwk, jws
    except ImportError as exc:
        raise RuntimeError(
            "stress_sync.py requires the 'jwcrypto' package. Install it with: pip install jwcrypto"
        ) from exc
    return jwe, jwk, jws


def _build_crypto_context(project: str, server_pub_pem: str, client_priv_pem: str) -> HttpCryptoContext:
    jwe_mod, jwk_mod, jws_mod = _load_jwcrypto()
    server_pub = jwk_mod.JWK.from_pem(server_pub_pem.encode("utf-8"))
    client_priv = jwk_mod.JWK.from_pem(client_priv_pem.encode("utf-8"))
    return HttpCryptoContext(
        project=project,
        server_pub_pem=server_pub_pem,
        client_priv_pem=client_priv_pem,
        server_pub_jwk=server_pub,
        client_priv_jwk=client_priv,
        server_pub_kid=server_pub.thumbprint(),
        client_priv_kid=client_priv.thumbprint(),
        jwe_mod=jwe_mod,
        jws_mod=jws_mod,
    )


def _init_crypto_worker(project: str, server_pub_pem: str, client_priv_pem: str) -> None:
    global _worker_crypto_ctx
    try:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    except (ValueError, OSError):
        pass
    _worker_crypto_ctx = _build_crypto_context(project, server_pub_pem, client_priv_pem)


async def _wrap_async(ctx: HttpCryptoContext, data: dict[str, Any]) -> str:
    return await run_in_thread(_wrap_payload, ctx, data)


async def _unwrap_async(ctx: HttpCryptoContext, token_str: str) -> Any:
    return await run_in_thread(_unwrap_payload, ctx, token_str)


def _wrap_payload(ctx: HttpCryptoContext, data: dict[str, Any]) -> str:
    payload_bytes = json.dumps(data).encode("utf-8")
    jws_token = ctx.jws_mod.JWS(payload_bytes)
    jws_token.add_signature(
        ctx.client_priv_jwk,
        header=json.dumps({"alg": "RS256", "kid": ctx.client_priv_kid}),
    )
    claims = {"data": data, "sign": jws_token.serialize()}
    protected_header = {
        "alg": "RSA-OAEP-256",
        "enc": "A256CBC-HS512",
        "typ": "JWE",
        "kid": ctx.server_pub_kid,
    }
    jwe_token = ctx.jwe_mod.JWE(
        json.dumps(claims).encode("utf-8"),
        recipient=ctx.server_pub_jwk,
        protected=protected_header,
    )
    return jwe_token.serialize()


def _unwrap_payload(ctx: HttpCryptoContext, token_str: str) -> Any:
    jwe_token = ctx.jwe_mod.JWE()
    jwe_token.deserialize(token_str, key=ctx.client_priv_jwk)
    jwt = json.loads(jwe_token.payload.decode("utf-8"))
    jws_token = ctx.jws_mod.JWS()
    jws_token.deserialize(jwt["sign"])
    jws_token.verify(ctx.server_pub_jwk)
    return jwt["data"]


async def init_http_crypto(
    http_client: httpx.AsyncClient,
    base_url: str,
    project: str,
) -> HttpCryptoContext:
    keys_url = f"{base_url}/api/v1/public/keys/project/"
    resp = await http_client.post(
        keys_url,
        json={"project": project, "pms": "apt", "platform": "Linux", "architecture": "amd64"},
        timeout=15.0,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Failed to fetch project keys from {keys_url}: HTTP {resp.status_code} {resp.text[:240]}")
    data = resp.json()
    return _build_crypto_context(project, data["migasfree-server.pub"], data["migasfree-client.pri"])


async def _http_safe_post(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    url: str,
    data: dict[str, Any],
    timeout: float = 15.0,
    inline_crypto: bool = False,
) -> httpx.Response:
    wrapped = _wrap_payload(ctx, data) if inline_crypto else await _wrap_async(ctx, data)
    return await http_client.post(
        url,
        json={"msg": wrapped, "project": ctx.project},
        timeout=timeout,
    )


async def _post_with_retry(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    url: str,
    data: dict[str, Any],
    attempts: int = 3,
    timeout: float = 15.0,
) -> httpx.Response:
    last_exc: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return await _http_safe_post(http_client, ctx, url, data, timeout=timeout)
        except httpx.HTTPError as exc:
            last_exc = exc
            if attempt < attempts:
                await asyncio.sleep(0.25 * attempt)
    assert last_exc is not None
    raise last_exc


async def _register_http_client(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    base_url: str,
    fqdn: str,
    idx: int,
) -> HttpClientState:
    name = f"{CLIENT_NAME_PREFIX}{idx:03d}"
    client_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{fqdn}.{name}")).upper()
    ip_address = f"192.0.2.{(idx % 250) + 1}"

    id_resp = await _post_with_retry(
        http_client,
        ctx,
        f"{base_url}/api/v1/safe/computers/id/",
        {"uuid": client_uuid, "name": name},
    )
    if id_resp.status_code == 200:
        body = id_resp.json()
        unwrapped = await _unwrap_async(ctx, body["msg"]) if "msg" in body else body
        return HttpClientState(
            index=idx,
            name=name,
            uuid=client_uuid,
            ip_address=ip_address,
            computer_id=int(unwrapped),
        )

    resp = await _post_with_retry(
        http_client,
        ctx,
        f"{base_url}/api/v1/safe/computers/",
        {
            "uuid": client_uuid,
            "name": name,
            "ip_address": ip_address,
            "username": "",
            "password": "",
        },
    )
    if resp.status_code not in (200, 201):
        detail = resp.text[:200]
        try:
            err_body = resp.json()
            if "msg" in err_body:
                detail = str(await _unwrap_async(ctx, err_body["msg"]))
        except Exception:
            pass
        raise RuntimeError(f"{name}: registration failed HTTP {resp.status_code}: {detail}")
    body = resp.json()
    unwrapped = await _unwrap_async(ctx, body["msg"]) if "msg" in body else body
    computer_id = int(unwrapped["id"])
    return HttpClientState(
        index=idx,
        name=name,
        uuid=client_uuid,
        ip_address=ip_address,
        computer_id=computer_id,
    )


async def ensure_http_pool(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    current_pool: list[HttpClientState],
    target_size: int,
    base_url: str,
    fqdn: str,
) -> list[HttpClientState]:
    if len(current_pool) >= target_size:
        return current_pool
    missing = list(range(len(current_pool) + 1, target_size + 1))
    print(f"[pool] Registering {len(missing)} HTTP client(s) (total pool: {target_size})...")
    sem = asyncio.Semaphore(10)

    async def _reg_one(idx: int) -> HttpClientState:
        async with sem:
            return await _register_http_client(http_client, ctx, base_url, fqdn, idx)

    new_clients = await asyncio.gather(*(_reg_one(idx) for idx in missing))
    current_pool.extend(new_clients)
    return current_pool


def _classify_http_status(status_code: int) -> str | None:
    if status_code in (200, 201):
        return None
    if status_code == 429:
        return "http_429"
    if 500 <= status_code <= 504:
        return "http_5xx"
    return f"http_{status_code}"


async def http_sync_attempt_once(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    client: HttpClientState,
    base_url: str,
    availability_url: str | None,
    endpoint_latencies: dict[str, list[float]] | None = None,
) -> tuple[int | str | None, str, float, str | None]:
    t0 = time.monotonic()
    avail_code: int | str | None = None
    try:
        if availability_url:
            t_call = time.monotonic()
            ar = await http_client.post(availability_url, timeout=10.0)
            if endpoint_latencies is not None:
                endpoint_latencies.setdefault("availability", []).append(time.monotonic() - t_call)
            avail_code = ar.status_code
            if ar.status_code == 429:
                return avail_code, "http_429", time.monotonic() - t0, f"{client.name}: availability returned HTTP 429"

        start_iso = datetime.now(timezone.utc).isoformat()
        cid = client.computer_id
        calls = [
            ("/api/v1/safe/computers/properties/", {"id": cid}),
            (
                "/api/v1/safe/computers/attributes/",
                {
                    "id": cid,
                    "uuid": client.uuid,
                    "name": client.name,
                    "ip_address": client.ip_address,
                    "sync_user": "root",
                    "sync_fullname": "root",
                    "sync_attributes": {},
                },
            ),
            ("/api/v1/safe/computers/faults/definitions/", {"id": cid}),
            ("/api/v1/safe/computers/faults/", {"id": cid, "faults": {}}),
            ("/api/v1/safe/computers/repositories/", {"id": cid}),
            ("/api/v1/safe/computers/packages/mandatory/", {"id": cid}),
            (
                "/api/v1/safe/computers/software/",
                {"id": cid, "inventory": [], "history": {"installed": [], "uninstalled": []}},
            ),
            ("/api/v1/safe/computers/traits/", {"id": cid}),
            (
                "/api/v1/safe/synchronizations/",
                {
                    "id": cid,
                    "start_date": start_iso,
                    "consumer": "migasfree-stress-http",
                    "pms_status_ok": True,
                },
            ),
            ("/api/v1/safe/eot/", {"id": cid}),
        ]
        for path, payload in calls:
            t_call = time.monotonic()
            resp = await _http_safe_post(
                http_client,
                ctx,
                f"{base_url}{path}",
                payload,
                inline_crypto=True,
            )
            if endpoint_latencies is not None:
                endpoint_latencies.setdefault(path, []).append(time.monotonic() - t_call)
            err_kind = _classify_http_status(resp.status_code)
            if err_kind is not None:
                return (
                    avail_code,
                    err_kind,
                    time.monotonic() - t0,
                    f"{client.name} {path} -> HTTP {resp.status_code}: {resp.text[:200]}",
                )
        return avail_code, "ok", time.monotonic() - t0, None
    except httpx.HTTPError as exc:
        return avail_code, "conn_err", time.monotonic() - t0, f"{client.name}: {type(exc).__name__}: {exc}"


async def http_client_worker(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    client: HttpClientState,
    base_url: str,
    availability_url: str | None,
    deadline: float,
    think_time: float,
    stop_event: asyncio.Event,
    stats: Counter,
    avail_stats: Counter,
    latencies: list[float],
    errors: list[str],
    endpoint_latencies: dict[str, list[float]],
) -> None:
    while not stop_event.is_set() and time.monotonic() < deadline:
        avail_code, status, elapsed, err = await http_sync_attempt_once(
            http_client,
            ctx,
            client,
            base_url,
            availability_url,
            endpoint_latencies=endpoint_latencies,
        )
        if avail_code is not None:
            avail_stats[avail_code] += 1
        stats[status] += 1
        latencies.append(elapsed)
        if err and len(errors) < 5:
            errors.append(err)
        if status == "http_429":
            await asyncio.sleep(max(think_time, 1.0))
        elif think_time > 0:
            await asyncio.sleep(think_time)


def _run_http_shard(
    clients: list[HttpClientState],
    base_url: str,
    availability_url: str | None,
    deadline: float,
    think_time: float,
    verify: bool | str,
    admin_cert: tuple[str, str] | None = None,
) -> dict[str, Any]:
    """Run a shard of HTTP clients inside a dedicated process event loop and httpx pool."""
    if _worker_crypto_ctx is None:
        raise RuntimeError("HTTP shard crypto context not initialized")
    ctx = _worker_crypto_ctx

    async def _run() -> dict[str, Any]:
        stats: Counter = Counter()
        avail_stats: Counter = Counter()
        latencies: list[float] = []
        endpoint_latencies: dict[str, list[float]] = {}
        errors: list[str] = []
        step_stop = asyncio.Event()
        limits = httpx.Limits(
            max_connections=max(len(clients) * 2, 20),
            max_keepalive_connections=max(len(clients), 10),
        )
        ru_start = resource.getrusage(resource.RUSAGE_SELF)
        async with httpx.AsyncClient(verify=verify, cert=admin_cert, limits=limits) as http_client:
            workers = [
                asyncio.create_task(
                    http_client_worker(
                        http_client,
                        ctx,
                        client,
                        base_url,
                        availability_url,
                        deadline,
                        think_time,
                        step_stop,
                        stats,
                        avail_stats,
                        latencies,
                        errors,
                        endpoint_latencies,
                    )
                )
                for client in clients
            ]
            await asyncio.gather(*workers)
        ru_end = resource.getrusage(resource.RUSAGE_SELF)
        cpu_seconds = max(0.0, (ru_end.ru_utime + ru_end.ru_stime) - (ru_start.ru_utime + ru_start.ru_stime))

        return {
            "stats": dict(stats),
            "avail_stats": dict(avail_stats),
            "latencies": latencies,
            "endpoint_latencies": endpoint_latencies,
            "errors": errors,
            "cpu_seconds": cpu_seconds,
        }

    return asyncio.run(_run())


async def run_http_step(
    clients: list[HttpClientState],
    shard_pool: ProcessPoolExecutor,
    shard_count: int,
    verify: bool | str,
    metrics_client: httpx.AsyncClient,
    args: argparse.Namespace,
    base_url: str,
    metrics_url: str,
    availability_url: str,
    stop_event: asyncio.Event,
    admin_cert: tuple[str, str] | None = None,
) -> StepResult:
    concurrency = len(clients)
    stats: Counter = Counter()
    avail_stats: Counter = Counter()
    latencies: list[float] = []
    endpoint_raw_latencies: dict[str, list[float]] = {}
    snapshots: list[MetricSnapshot] = []
    errors: list[str] = []

    step_stop = asyncio.Event()
    step_start = time.monotonic()
    deadline = step_start + args.step_duration
    worker_availability_url = None if args.no_availability_check else availability_url

    async def _bridge_global_stop() -> None:
        await stop_event.wait()
        step_stop.set()

    bridge = asyncio.create_task(_bridge_global_stop())
    poller = asyncio.create_task(
        poll_manager(
            metrics_client,
            metrics_url,
            args.poll_interval,
            step_stop,
            snapshots,
        )
    )

    shards = [clients[i::shard_count] for i in range(shard_count)]
    shards = [shard for shard in shards if shard]
    loop = asyncio.get_running_loop()
    shard_tasks = [
        loop.run_in_executor(
            shard_pool,
            _run_http_shard,
            shard,
            base_url,
            worker_availability_url,
            deadline,
            args.think_time,
            verify,
            admin_cert,
        )
        for shard in shards
    ]
    shard_results = await asyncio.gather(*shard_tasks)

    elapsed_seconds = time.monotonic() - step_start
    step_stop.set()
    await poller
    bridge.cancel()
    await asyncio.gather(bridge, return_exceptions=True)

    gen_cpu_seconds = 0.0
    for sr in shard_results:
        stats.update(sr["stats"])
        avail_stats.update(sr["avail_stats"])
        latencies.extend(sr["latencies"])
        gen_cpu_seconds += float(sr.get("cpu_seconds", 0.0))
        for path, vals in sr["endpoint_latencies"].items():
            endpoint_raw_latencies.setdefault(path, []).extend(vals)
        if len(errors) < 5:
            errors.extend(sr["errors"][: 5 - len(errors)])

    return _build_step_result(
        concurrency=concurrency,
        stats=stats,
        avail_stats=avail_stats,
        latencies=latencies,
        snapshots=snapshots,
        errors=errors,
        elapsed_seconds=elapsed_seconds,
        endpoint_raw_latencies=endpoint_raw_latencies,
        gen_cpu_seconds=gen_cpu_seconds,
    )


def _pgpool_window_metrics(res: StepResult) -> dict[str, float]:
    """Normalize Pgpool counter deltas to the actual elapsed Manager snapshot window."""
    ts_values = sorted(
        {
            s.ts
            for s in res.snapshots
            if s.select_cnt > 0 or s.write_cnt > 0 or s.pgpool_slots_total > 0
        }
    )
    ts_elapsed = (ts_values[-1] - ts_values[0]) if len(ts_values) >= 2 else 0.0
    if ts_elapsed > 0 and res.elapsed_seconds > 0 and res.ok_syncs > 0:
        est_syncs = (res.ok_syncs / res.elapsed_seconds) * ts_elapsed
    else:
        est_syncs = 0.0
    if est_syncs <= 0:
        return {
            "ts_elapsed_seconds": round(ts_elapsed, 2),
            "client_conns_per_sync": 0.0,
            "selects_per_sync": 0.0,
            "writes_per_sync": 0.0,
        }
    return {
        "ts_elapsed_seconds": round(ts_elapsed, 2),
        "client_conns_per_sync": round(res.delta_client_connections / est_syncs, 2),
        "selects_per_sync": round(res.delta_selects / est_syncs, 2),
        "writes_per_sync": round(res.delta_writes / est_syncs, 2),
    }


def _compute_pgpool_overall(results: list[StepResult]) -> dict[str, Any] | None:
    """Compute run-wide Pgpool per-sync ratios across deduplicated Manager snapshots."""
    by_ts: dict[float, MetricSnapshot] = {}
    for res in results:
        for snap in res.snapshots:
            if snap.select_cnt > 0 or snap.write_cnt > 0 or snap.pgpool_slots_total > 0:
                by_ts[snap.ts] = snap
    if len(by_ts) < 2:
        return None
    ordered = [by_ts[t] for t in sorted(by_ts)]
    ts_elapsed = ordered[-1].ts - ordered[0].ts
    delta_selects = _compute_counter_delta([s.select_cnt for s in ordered])
    delta_writes = _compute_counter_delta([s.write_cnt for s in ordered])
    delta_db_errors = _compute_counter_delta([s.error_cnt for s in ordered])
    delta_client_conns = _compute_counter_delta([s.pgpool_client_connections for s in ordered])
    total_ok = sum(r.ok_syncs for r in results)
    if total_ok <= 0 or (delta_selects == 0 and delta_writes == 0 and delta_client_conns == 0):
        return None
    return {
        "ts_elapsed_seconds": round(ts_elapsed, 2),
        "total_ok_syncs": total_ok,
        "delta_client_connections": delta_client_conns,
        "delta_selects": delta_selects,
        "delta_writes": delta_writes,
        "delta_db_errors": delta_db_errors,
        "client_conns_per_sync": round(delta_client_conns / total_ok, 2),
        "selects_per_sync": round(delta_selects / total_ok, 2),
        "writes_per_sync": round(delta_writes / total_ok, 2),
    }


def print_result(result: StepResult, show_error: bool) -> None:
    rate = (result.ok_syncs / result.elapsed_seconds) if result.elapsed_seconds > 0 else 0.0
    duration_part = f"  ({result.elapsed_seconds:.1f}s)" if result.elapsed_seconds > 0 else ""
    sat_text = "yes" if result.ever_saturated else "no"
    print(f"Step N={result.concurrency}  [{result.outcome}]{duration_part}")
    print(
        f"  Syncs        : {result.ok_syncs} ok ({rate:.1f}/s) | "
        f"{result.http_429_syncs} blocked (429) | "
        f"{result.http_5xx_syncs} server errors (5xx) | "
        f"{result.other_err_syncs} other errors"
    )
    if result.avail_200 or result.avail_429 or result.avail_other:
        avail_parts = [f"{result.avail_200} ok (200)", f"{result.avail_429} blocked (429)"]
        if result.avail_other:
            avail_parts.append(f"{result.avail_other} other")
        print(f"  Availability : {' | '.join(avail_parts)}")
    print(
        f"  Sync time    : avg {result.avg_latency:.2f}s | p50 {result.p50_latency:.2f}s | "
        f"p95 {result.p95_latency:.2f}s | p99 {result.p99_latency:.2f}s | max {result.max_latency:.2f}s"
    )
    print(
        f"  Server load  : core CPU {result.max_core_cpu:.1f}% | DB CPU {result.max_db_cpu:.1f}% | "
        f"DB latency {result.max_db_latency:.3f}s | "
        f"queue {result.max_queued} | saturated: {sat_text}"
    )
    if (
        result.max_pgpool_cpu > 0
        or result.pgpool_slots_total > 0
        or result.delta_selects > 0
        or result.delta_writes > 0
    ):
        parts: list[str] = []
        if result.max_pgpool_cpu > 0:
            parts.append(f"CPU {result.max_pgpool_cpu:.1f}%")
        if result.pgpool_slots_total > 0:
            parts.append(
                f"slots {result.max_pgpool_active}/{result.max_pgpool_connected}/{result.pgpool_slots_total}"
            )
        pg_norm = _pgpool_window_metrics(result)
        if pg_norm["client_conns_per_sync"] > 0:
            parts.append(f"conns/sync {pg_norm['client_conns_per_sync']:.1f}")
        if result.delta_selects > 0 or result.delta_writes > 0:
            if pg_norm["ts_elapsed_seconds"] > 0 and result.ok_syncs > 0:
                parts.append(
                    f"Q/sync {pg_norm['selects_per_sync']:.1f} sel / "
                    f"{pg_norm['writes_per_sync']:.1f} wri"
                )
            else:
                parts.append(f"Q {result.delta_selects} sel / {result.delta_writes} wri")
        print(f"  Pgpool       : {' | '.join(parts)}")
    print(f"  Gen load     : CPU {result.gen_cpu_pct:.1f}% ({result.gen_cpu_seconds:.1f}s CPU time)")
    if show_error and result.sample_error:
        print(f"  Sample error : {result.sample_error}")


def _detect_throughput_plateau(results: list[StepResult]) -> dict[str, Any] | None:
    """Detect the first step where higher concurrency stops increasing throughput and queues latency."""
    ordered = sorted(results, key=lambda r: r.concurrency)
    for prev, curr in zip(ordered, ordered[1:]):
        if prev.concurrency <= 0 or curr.concurrency <= prev.concurrency:
            continue
        if prev.elapsed_seconds <= 0 or curr.elapsed_seconds <= 0:
            continue
        prev_rate = prev.ok_syncs / prev.elapsed_seconds
        curr_rate = curr.ok_syncs / curr.elapsed_seconds
        if prev_rate <= 0:
            continue
        conc_ratio = curr.concurrency / prev.concurrency
        rate_gain = (curr_rate - prev_rate) / prev_rate
        p50_ratio = (curr.p50_latency / prev.p50_latency) if prev.p50_latency > 0 else 0.0
        if conc_ratio >= 1.25 and rate_gain <= 0.10 and p50_ratio >= 1.25:
            return {
                "from_concurrency": prev.concurrency,
                "next_concurrency": curr.concurrency,
                "from_rate": round(prev_rate, 2),
                "next_rate": round(curr_rate, 2),
                "rate_gain_pct": round(rate_gain * 100.0, 1),
                "from_p50_seconds": round(prev.p50_latency, 4),
                "next_p50_seconds": round(curr.p50_latency, 4),
                "from_core_cpu": round(prev.max_core_cpu, 2),
                "from_db_cpu": round(prev.max_db_cpu, 2),
                "from_gen_cpu_pct": round(prev.gen_cpu_pct, 1),
                "next_gen_cpu_pct": round(curr.gen_cpu_pct, 1),
            }
    return None


def _build_diagnostic_notes(
    results: list[StepResult],
    first_block: StepResult | None,
    limits: dict[str, Any],
    metrics_reachable: bool,
    plateau: dict[str, Any] | None = None,
) -> list[str]:
    notes: list[str] = []
    if not metrics_reachable:
        notes.append(
            "Manager metrics endpoint (/manager/v1/private/metrics/json) was not reachable. "
            "Check NETWORK_MNG (and --admin-cert/--admin-key when MTLS=True) to separate "
            "Manager saturation from per-IP rate limiting."
        )

    core_limit = limits.get("core_cpu")
    db_lat_limit = limits.get("db_latency")

    if first_block is not None:
        if first_block.outcome == "SATURATION":
            causes: list[str] = []
            if isinstance(core_limit, (int, float)) and first_block.max_core_cpu >= core_limit:
                causes.append(f"core_cpu ({first_block.max_core_cpu:.1f}% >= limit {core_limit}%)")
            if isinstance(db_lat_limit, (int, float)) and first_block.max_db_latency >= db_lat_limit:
                causes.append(f"db_latency ({first_block.max_db_latency:.3f}s >= limit {db_lat_limit}s)")
            cause_text = ", ".join(causes) if causes else "thresholds configured in Manager"
            notes.append(
                f"Manager saturation triggered at N={first_block.concurrency} ({cause_text}). "
                "Consider tuning core replicas, Gunicorn workers, PostgreSQL resources, or SYNC_MAX_* thresholds."
            )
            if first_block.max_db_cpu >= 80.0:
                notes.append(f"High PostgreSQL CPU observed (max {first_block.max_db_cpu:.1f}%) during saturation.")
        elif first_block.outcome == "RATE_LIMIT_429":
            notes.append(
                f"Per-IP rate limit hit at N={first_block.concurrency} while Manager stayed healthy. "
                "All virtual clients share one source IP (HAProxy RATE_LIMIT / DRF anon throttle)."
            )
        elif first_block.outcome == "BLOCKED_429_UNKNOWN":
            notes.append(
                f"HTTP 429 detected at N={first_block.concurrency}, but metrics/json was unavailable "
                "to distinguish Manager saturation from rate limiting."
            )
    elif results:
        notes.append(f"No 429 or saturation gate triggered up to N={results[-1].concurrency}.")

    if plateau is not None:
        notes.append(
            f"Throughput plateau detected from N={plateau['from_concurrency']} "
            f"({plateau['from_rate']:.1f}/s -> {plateau['next_rate']:.1f}/s at N={plateau['next_concurrency']}, "
            f"{plateau['rate_gain_pct']:+.1f}%) while p50 latency rose "
            f"{plateau['from_p50_seconds']:.2f}s -> {plateau['next_p50_seconds']:.2f}s."
        )
        if first_block is None and plateau["next_gen_cpu_pct"] < 80.0:
            notes.append(
                f"Manager saturation gate did not trigger during the plateau "
                f"(core_cpu max {plateau['from_core_cpu']:.1f}% vs limit {core_limit}%, "
                f"gen_cpu {plateau['next_gen_cpu_pct']:.1f}%). Inspect shared-host CPU, "
                "uvicorn workers, or pgpool connections."
            )

    max_gen_cpu = max((r.gen_cpu_pct for r in results), default=0.0)
    if max_gen_cpu >= 80.0:
        notes.append(
            f"Load generator CPU reached {max_gen_cpu:.1f}%; client-side RSA/HTTP overhead may be limiting throughput."
        )

    max_pgpool_cpu = max((r.max_pgpool_cpu for r in results), default=0.0)
    if max_pgpool_cpu >= 15.0:
        notes.append(
            f"High Pgpool CPU overhead observed (max {max_pgpool_cpu:.1f}%). "
            "Check load_balance_mode, consider PgBouncer (transaction pooling), or bypass Pgpool on single-node deployments."
        )

    slot_ratios = [
        (r.max_pgpool_active, r.pgpool_slots_total, r.concurrency)
        for r in results
        if r.pgpool_slots_total > 0
    ]
    if slot_ratios:
        peak_active, peak_total, peak_n = max(slot_ratios, key=lambda x: x[0] / x[1])
        if peak_active / peak_total >= 0.80:
            notes.append(
                f"Pgpool child slots neared saturation at N={peak_n} ({peak_active}/{peak_total} active)."
            )

    pgpool_overall = _compute_pgpool_overall(results)
    if pgpool_overall is not None:
        cps = pgpool_overall["client_conns_per_sync"]
        if cps >= 5.0:
            notes.append(
                f"High DB connection churn observed (~{cps:.1f} new Pgpool client connections/sync overall). "
                "Note: avoid Django CONN_MAX_AGE > 0 with Pgpool session pooling + ASGI threads; "
                "use PgBouncer (transaction pooling) or direct DB connection on single-node deployments."
            )
        sps = pgpool_overall["selects_per_sync"]
        if sps >= 30.0:
            notes.append(f"High SELECT query volume per sync (~{sps:.1f} SELECTs/sync overall).")
    else:
        conns_per_sync = [
            (_pgpool_window_metrics(r)["client_conns_per_sync"], r.concurrency)
            for r in results
            if r.ok_syncs > 0 and r.delta_client_connections > 0
        ]
        if conns_per_sync:
            peak_cps, peak_cps_n = max(conns_per_sync, key=lambda x: x[0])
            if peak_cps >= 5.0:
                notes.append(
                    f"High DB connection churn observed at N={peak_cps_n} (~{peak_cps:.1f} new Pgpool client connections/sync)."
                )
        sel_per_sync = [
            (_pgpool_window_metrics(r)["selects_per_sync"], r.concurrency)
            for r in results
            if r.ok_syncs > 0 and r.delta_selects > 0
        ]
        if sel_per_sync:
            peak_sps, peak_sps_n = max(sel_per_sync, key=lambda x: x[0])
            if peak_sps >= 30.0:
                notes.append(f"High SELECT query volume per sync at N={peak_sps_n} (~{peak_sps:.1f} SELECTs/sync).")

    total_5xx = sum(r.http_5xx_syncs for r in results)
    total_other = sum(r.other_err_syncs for r in results)
    if total_5xx > 0:
        notes.append(f"Detected {total_5xx} HTTP 5xx response(s); inspect core/proxy/db logs around the test window.")
    if total_other > 0:
        notes.append(f"Detected {total_other} other error(s) (connection/timeout); check sample errors.")

    agg_ep: dict[str, tuple[float, int]] = {}
    for r in results:
        for path, stats in r.endpoint_latencies.items():
            prev_p95, prev_cnt = agg_ep.get(path, (0.0, 0))
            agg_ep[path] = (max(prev_p95, stats.get("p95", 0.0)), prev_cnt + int(stats.get("count", 0)))
    if agg_ep:
        slowest_path, (slowest_p95, _) = max(agg_ep.items(), key=lambda kv: kv[1][0])
        if slowest_p95 > 0:
            notes.append(f"Slowest API endpoint by peak p95 latency: {slowest_path} ({slowest_p95:.3f}s).")

    return notes


def _serialize_snapshot(snap: MetricSnapshot) -> dict[str, Any]:
    data: dict[str, Any] = {
        "ts": round(snap.ts, 3),
        "saturated": snap.saturated,
        "core_cpu": round(snap.core_cpu, 2),
        "db_cpu": round(snap.db_cpu, 2),
        "db_latency": round(snap.db_latency, 4),
        "queued": snap.queued,
        "attempts": snap.attempts,
    }
    if snap.is_pgpool or snap.pgpool_cpu > 0 or snap.pgpool_slots_total > 0 or snap.select_cnt > 0:
        data["pgpool_cpu"] = round(snap.pgpool_cpu, 2)
        if snap.pgpool_slots_total > 0:
            data["pgpool_pools"] = {
                "total": snap.pgpool_slots_total,
                "active": snap.pgpool_slots_active,
                "connected": snap.pgpool_slots_connected,
                "backend_cached": snap.pgpool_backend_cached,
                "client_connections": snap.pgpool_client_connections,
            }
        data["select_cnt"] = snap.select_cnt
        data["write_cnt"] = snap.write_cnt
        data["error_cnt"] = snap.error_cnt
    return data


def build_report_data(
    args: argparse.Namespace,
    results: list[StepResult],
    first_block: StepResult | None,
    baseline: MetricSnapshot | None,
    server_limits: dict[str, Any],
    metrics_reachable: bool,
    metrics_url: str,
    availability_url: str,
    http_workers: int | None,
    started_at: str,
    finished_at: str,
    interrupted: bool,
) -> dict[str, Any]:
    cluster_nodes_source: list[Any] = baseline.cluster_nodes if baseline else []
    is_pgpool = baseline.is_pgpool if baseline else False
    if not cluster_nodes_source:
        for res in results:
            if res.snapshots:
                cluster_nodes_source = res.snapshots[-1].cluster_nodes
                is_pgpool = res.snapshots[-1].is_pgpool
                break

    steps_payload: list[dict[str, Any]] = []
    for res in results:
        rate = (res.ok_syncs / res.elapsed_seconds) if res.elapsed_seconds > 0 else 0.0
        pg_norm = _pgpool_window_metrics(res)
        steps_payload.append(
            {
                "concurrency": res.concurrency,
                "outcome": res.outcome,
                "elapsed_seconds": round(res.elapsed_seconds, 2),
                "syncs": {
                    "ok": res.ok_syncs,
                    "ok_per_second": round(rate, 2),
                    "http_429": res.http_429_syncs,
                    "http_5xx": res.http_5xx_syncs,
                    "other_errors": res.other_err_syncs,
                    "status_counts": res.status_counts,
                },
                "availability": {
                    "ok_200": res.avail_200,
                    "blocked_429": res.avail_429,
                    "other": res.avail_other,
                },
                "latency_seconds": {
                    "avg": round(res.avg_latency, 4),
                    "p50": round(res.p50_latency, 4),
                    "p95": round(res.p95_latency, 4),
                    "p99": round(res.p99_latency, 4),
                    "max": round(res.max_latency, 4),
                },
                "server": {
                    "ever_saturated": res.ever_saturated,
                    "metrics_samples": res.metrics_samples,
                    "avg_core_cpu": round(res.avg_core_cpu, 2),
                    "max_core_cpu": round(res.max_core_cpu, 2),
                    "avg_db_cpu": round(res.avg_db_cpu, 2),
                    "max_db_cpu": round(res.max_db_cpu, 2),
                    "avg_db_latency": round(res.avg_db_latency, 4),
                    "max_db_latency": round(res.max_db_latency, 4),
                    "max_queued": res.max_queued,
                    "delta_attempts": res.delta_attempts,
                    "pgpool": {
                        "avg_cpu": round(res.avg_pgpool_cpu, 2),
                        "max_cpu": round(res.max_pgpool_cpu, 2),
                        "slots_total": res.pgpool_slots_total,
                        "max_slots_active": res.max_pgpool_active,
                        "max_slots_connected": res.max_pgpool_connected,
                        "max_backend_cached": res.max_pgpool_backend_cached,
                        "delta_client_connections": res.delta_client_connections,
                        "ts_elapsed_seconds": pg_norm["ts_elapsed_seconds"],
                        "client_conns_per_sync": pg_norm["client_conns_per_sync"],
                        "delta_selects": res.delta_selects,
                        "delta_writes": res.delta_writes,
                        "delta_db_errors": res.delta_db_errors,
                        "selects_per_sync": pg_norm["selects_per_sync"],
                        "writes_per_sync": pg_norm["writes_per_sync"],
                    },
                },
                "generator": {
                    "cpu_seconds": round(res.gen_cpu_seconds, 2),
                    "cpu_pct": round(res.gen_cpu_pct, 1),
                    "busy_cores": round(res.gen_cpu_seconds / res.elapsed_seconds, 2)
                    if res.elapsed_seconds > 0
                    else 0.0,
                },
                "endpoint_latencies": res.endpoint_latencies,
                "sample_errors": list(res.errors),
                "snapshots": [_serialize_snapshot(s) for s in res.snapshots],
            }
        )

    ok_steps = [r.concurrency for r in results if r.outcome == "OK"]
    first_block_data = None
    if first_block is not None:
        first_block_data = {
            "concurrency": first_block.concurrency,
            "outcome": first_block.outcome,
            "max_core_cpu": round(first_block.max_core_cpu, 2),
            "max_db_cpu": round(first_block.max_db_cpu, 2),
            "max_db_latency": round(first_block.max_db_latency, 4),
            "max_queued": first_block.max_queued,
            "http_429_syncs": first_block.http_429_syncs,
            "avail_429": first_block.avail_429,
        }

    plateau = _detect_throughput_plateau(results)
    pgpool_overall = _compute_pgpool_overall(results)
    notes = _build_diagnostic_notes(results, first_block, server_limits, metrics_reachable, plateau=plateau)

    return {
        "schema_version": REPORT_SCHEMA_VERSION,
        "started_at": started_at,
        "finished_at": finished_at,
        "interrupted": interrupted,
        "generator": {
            "mode": "http",
            "cpu_count": os.cpu_count() or 1,
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "http_workers": http_workers,
            "http_client_mtls": bool(args.admin_cert and args.admin_key),
        },
        "config": {
            "fqdn": args.fqdn,
            "protocol": args.protocol,
            "project": args.project,
            "steps": args.steps,
            "step_duration_seconds": args.step_duration,
            "think_time_seconds": args.think_time,
            "poll_interval_seconds": args.poll_interval,
            "availability_check": not bool(args.no_availability_check),
            "continue_on_block": bool(args.continue_on_block),
            "metrics_url": metrics_url,
            "availability_url": availability_url,
        },
        "server": {
            "metrics_reachable": metrics_reachable,
            "limits": server_limits,
            "is_pgpool": is_pgpool,
            "cluster_node_count": len(cluster_nodes_source),
            "cluster_nodes": cluster_nodes_source,
            "baseline": _serialize_snapshot(baseline) if baseline else None,
        },
        "steps": steps_payload,
        "summary": {
            "steps_executed": len(results),
            "max_ok_concurrency": max(ok_steps) if ok_steps else None,
            "first_block": first_block_data,
            "throughput_plateau": plateau,
            "pgpool_overall": pgpool_overall,
            "notes": notes,
        },
    }


def render_markdown_report(report: dict[str, Any]) -> str:
    cfg = report["config"]
    gen = report["generator"]
    srv = report["server"]
    summary = report["summary"]
    limits = srv.get("limits") or {}

    mtls_mode = "yes (reusing admin certificate)" if gen.get("http_client_mtls") else "no"
    lines: list[str] = [
        "# Migasfree Sync Stress Test Report",
        "",
        f"- **Schema version**: `{report['schema_version']}`",
        f"- **Started (UTC)**: `{report['started_at']}`",
        f"- **Finished (UTC)**: `{report['finished_at']}`",
        f"- **Target**: `{cfg['protocol']}://{cfg['fqdn']}` (project: `{cfg['project']}`)",
        f"- **Steps**: `{cfg['steps']}` (`{cfg['step_duration_seconds']}s` each, think-time `{cfg['think_time_seconds']}s`)",
    ]
    if report.get("interrupted"):
        lines.append("- **Interrupted**: `yes` (partial results)")
    lines.extend(
        [
            "",
            "## Load Generator",
            "",
            f"- **CPUs**: `{gen['cpu_count']}`",
            f"- **Python**: `{gen['python_version']}`",
            f"- **Platform**: `{gen['platform']}`",
            f"- **HTTP worker processes**: `{gen.get('http_workers')}`",
            f"- **HTTP client mTLS**: `{mtls_mode}`",
            "",
            "## Server Configuration & Baseline",
            "",
            f"- **Metrics reachable**: `{'yes' if srv['metrics_reachable'] else 'no'}`",
            f"- **Pgpool**: `{'yes' if srv['is_pgpool'] else 'no'}`",
            f"- **Cluster nodes reported**: `{srv['cluster_node_count']}`",
            f"- **Limits**: `core_cpu={limits.get('core_cpu')}%`, "
            f"`db_latency={limits.get('db_latency')}s`, "
            f"`recording_interval={limits.get('recording_interval')}s`",
        ]
    )
    baseline = srv.get("baseline")
    if baseline:
        lines.append(
            f"- **Baseline**: `saturated={baseline['saturated']}`, "
            f"`core_cpu={baseline['core_cpu']:.1f}%`, "
            f"`db_cpu={baseline['db_cpu']:.1f}%`, "
            f"`db_latency={baseline['db_latency']:.4f}s`, "
            f"`queued={baseline['queued']}`"
        )

    lines.extend(["", "## Summary", ""])
    first_block = summary.get("first_block")
    if first_block:
        lines.append(
            f"- **First block**: `N={first_block['concurrency']}` -> **`{first_block['outcome']}`** "
            f"(core CPU max `{first_block['max_core_cpu']:.1f}%`, "
            f"DB CPU max `{first_block['max_db_cpu']:.1f}%`, "
            f"DB lat max `{first_block['max_db_latency']:.4f}s`, "
            f"sync 429 `{first_block['http_429_syncs']}`, "
            f"avail 429 `{first_block['avail_429']}`)"
        )
    else:
        lines.append(f"- **First block**: none (max OK `N={summary.get('max_ok_concurrency')}`)")

    if summary.get("notes"):
        lines.append("")
        for note in summary["notes"]:
            lines.append(f"- {note}")

    lines.extend(
        [
            "",
            "## Step Results",
            "",
            "| N | Outcome | OK (rate) | 429 | 5xx | Other | Avail 200/429 | p50 | p95 | p99 | max | Core CPU max | DB CPU max | DB lat max | Queue max | Gen CPU |",
            "| ---: | :--- | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for step in report["steps"]:
        s = step["syncs"]
        a = step["availability"]
        lat = step["latency_seconds"]
        sv = step["server"]
        sg = step.get("generator") or {}
        lines.append(
            f"| {step['concurrency']} | `{step['outcome']}` | {s['ok']} ({s['ok_per_second']:.1f}/s) "
            f"| {s['http_429']} | {s['http_5xx']} | {s['other_errors']} "
            f"| {a['ok_200']}/{a['blocked_429']} "
            f"| {lat['p50']:.2f}s | {lat['p95']:.2f}s | {lat['p99']:.2f}s | {lat['max']:.2f}s "
            f"| {sv['max_core_cpu']:.1f}% | {sv['max_db_cpu']:.1f}% "
            f"| {sv['max_db_latency']:.3f}s | {sv['max_queued']} | {sg.get('cpu_pct', 0.0):.1f}% |"
        )

    has_pgpool_data = bool(srv.get("is_pgpool")) or any(
        (step["server"].get("pgpool") or {}).get("max_cpu", 0) > 0
        or (step["server"].get("pgpool") or {}).get("slots_total", 0) > 0
        or (step["server"].get("pgpool") or {}).get("delta_selects", 0) > 0
        for step in report["steps"]
    )
    if has_pgpool_data:
        lines.extend(
            [
                "",
                "## Pgpool & Database Metrics",
                "",
                "| N | Pgpool CPU avg/max | Slots active/conn/total | Client conns/sync | Selects (per sync) | Writes (per sync) | DB errors |",
                "| ---: | :---: | :---: | ---: | ---: | ---: | ---: |",
            ]
        )
        for step in report["steps"]:
            pg = step["server"].get("pgpool") or {}
            total = pg.get("slots_total", 0)
            slots_str = (
                f"{pg.get('max_slots_active', 0)}/{pg.get('max_slots_connected', 0)}/{total}"
                if total > 0
                else "n/a"
            )
            conns_str = f"{pg.get('client_conns_per_sync', 0.0):.1f}" if total > 0 else "n/a"
            lines.append(
                f"| {step['concurrency']} | {pg.get('avg_cpu', 0.0):.1f}%/{pg.get('max_cpu', 0.0):.1f}% "
                f"| {slots_str} | {conns_str} "
                f"| {pg.get('delta_selects', 0)} ({pg.get('selects_per_sync', 0.0):.1f}) "
                f"| {pg.get('delta_writes', 0)} ({pg.get('writes_per_sync', 0.0):.1f}) "
                f"| {pg.get('delta_db_errors', 0)} |"
            )
        pg_overall = summary.get("pgpool_overall")
        if pg_overall:
            lines.extend(
                [
                    "",
                    f"**Overall ({pg_overall['ts_elapsed_seconds']:.1f}s snapshot window, "
                    f"{pg_overall['total_ok_syncs']} ok syncs)**: "
                    f"`{pg_overall['client_conns_per_sync']:.1f}` client conns/sync, "
                    f"`{pg_overall['selects_per_sync']:.1f}` SELECTs/sync, "
                    f"`{pg_overall['writes_per_sync']:.1f}` WRITEs/sync, "
                    f"`{pg_overall['delta_db_errors']}` DB errors.",
                ]
            )

    ep_agg: dict[str, dict[str, float]] = {}
    for step in report["steps"]:
        for path, stats in (step.get("endpoint_latencies") or {}).items():
            cur = ep_agg.get(path)
            if cur is None:
                ep_agg[path] = {
                    "count": stats.get("count", 0),
                    "p95_peak": stats.get("p95", 0.0),
                    "max_peak": stats.get("max", 0.0),
                    "avg_weighted": stats.get("avg", 0.0) * stats.get("count", 0),
                }
            else:
                cnt = stats.get("count", 0)
                cur["count"] += cnt
                cur["p95_peak"] = max(cur["p95_peak"], stats.get("p95", 0.0))
                cur["max_peak"] = max(cur["max_peak"], stats.get("max", 0.0))
                cur["avg_weighted"] += stats.get("avg", 0.0) * cnt

    if ep_agg:
        lines.extend(
            [
                "",
                "## Endpoint Latency Breakdown",
                "",
                "| Endpoint | Calls | Avg | Peak p95 | Peak max |",
                "| :--- | ---: | ---: | ---: | ---: |",
            ]
        )
        for path, agg in sorted(ep_agg.items(), key=lambda kv: kv[1]["p95_peak"], reverse=True):
            avg = (agg["avg_weighted"] / agg["count"]) if agg["count"] else 0.0
            lines.append(
                f"| `{path}` | {int(agg['count'])} | {avg:.3f}s | {agg['p95_peak']:.3f}s | {agg['max_peak']:.3f}s |"
            )

    errors_found = [
        (step["concurrency"], err)
        for step in report["steps"]
        for err in step.get("sample_errors", [])
    ]
    if errors_found:
        lines.extend(["", "## Sample Errors", ""])
        for n, err in errors_found[:10]:
            cleaned = err.replace("\n", " ").strip()
            lines.append(f"- **N={n}**: `{cleaned}`")

    lines.extend(
        [
            "",
            "## Before Sharing",
            "",
            "- Share both the `.json` (for full time-series analysis) and `.md` (for quick review) files.",
            "",
        ]
    )
    return "\n".join(lines)


def resolve_report_paths(args: argparse.Namespace, timestamp_slug: str) -> tuple[Path | None, Path | None]:
    json_path = Path(args.output_json) if args.output_json else None
    md_path = Path(args.output_md) if args.output_md else None
    if args.report_dir:
        report_dir = Path(args.report_dir)
        if json_path is None:
            json_path = report_dir / f"stress-report-{timestamp_slug}.json"
        if md_path is None:
            md_path = report_dir / f"stress-report-{timestamp_slug}.md"
    return json_path, md_path


def write_reports(report: dict[str, Any], json_path: Path | None, md_path: Path | None) -> None:
    if json_path is not None:
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[report] Wrote JSON report: {json_path}")
    if md_path is not None:
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(render_markdown_report(report), encoding="utf-8")
        print(f"[report] Wrote Markdown report: {md_path}")


async def run_benchmark(args: argparse.Namespace) -> int:
    if not args.fqdn:
        print("Error: --fqdn is required (or export FQDN).", file=sys.stderr)
        return 2

    if bool(args.admin_cert) != bool(args.admin_key):
        print("Error: --admin-cert and --admin-key must be provided together.", file=sys.stderr)
        return 2

    try:
        _load_jwcrypto()
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    base_url = f"{args.protocol}://{args.fqdn}"
    metrics_url = args.metrics_url or f"{base_url}/manager/v1/private/metrics/json"
    availability_url = args.availability_url or f"{base_url}/manager/v1/public/synchronizations/availability/"
    verify: bool | str = False if args.insecure else (args.ca_cert or True)
    admin_cert = (
        (os.path.abspath(args.admin_cert), os.path.abspath(args.admin_key))
        if args.admin_cert
        else None
    )

    print(f"Target FQDN     : {args.fqdn} ({args.protocol})")
    print(f"Steps           : {args.steps} ({args.step_duration}s each, think-time={args.think_time}s)")
    print(f"Metrics URL     : {metrics_url}")
    print(f"Availability URL: {availability_url}")
    if admin_cert:
        print("mTLS            : reusing admin certificate (--admin-cert/--admin-key)")
    if args.step_duration <= 15:
        print("[warn] --step-duration <= 15s may finish before Manager refreshes metrics (default 15s).")

    if args.dry_run:
        print("[dry-run] Checking metrics & availability endpoints...")
        async with httpx.AsyncClient(verify=verify, cert=admin_cert) as metrics_client:
            async with httpx.AsyncClient(verify=verify, cert=admin_cert) as avail_client:
                try:
                    mr = await metrics_client.get(metrics_url, timeout=5.0)
                    print(f"[dry-run] metrics/json -> HTTP {mr.status_code}")
                    if mr.status_code == 200:
                        data = mr.json()
                        print(f"          limits={data.get('limits')} current={data.get('current')}")
                except httpx.HTTPError as exc:
                    print(f"[dry-run] metrics/json error: {exc}")
                try:
                    ar = await avail_client.post(availability_url, timeout=5.0)
                    print(f"[dry-run] availability -> HTTP {ar.status_code}")
                except httpx.HTTPError as exc:
                    print(f"[dry-run] availability error: {exc}")
        return 0

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            loop.add_signal_handler(sig, stop_event.set)
        except NotImplementedError:
            pass

    http_pool: list[HttpClientState] = []
    results: list[StepResult] = []
    first_block: StepResult | None = None
    baseline_snapshot: MetricSnapshot | None = None
    server_limits: dict[str, Any] = {}
    metrics_reachable = False
    started_dt = datetime.now(timezone.utc)
    started_at = started_dt.isoformat()
    timestamp_slug = started_dt.strftime("%Y%m%d-%H%M%SZ")

    max_workers = max(16, (os.cpu_count() or 1) * 2)
    http_workers = min(max(args.steps), max(1, os.cpu_count() or 1))
    print(f"Thread pool     : {max_workers} workers")
    print(f"HTTP workers    : {http_workers} processes (sharded event loops + local RSA)")

    global _executor
    with ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="stress") as executor:
        _executor = executor
        try:
            async with httpx.AsyncClient(verify=verify, cert=admin_cert) as metrics_client:
                try:
                    mr = await metrics_client.get(metrics_url, timeout=5.0)
                    if mr.status_code == 200:
                        data = mr.json()
                        baseline_snapshot = _snapshot_from_payload(data)
                        server_limits = baseline_snapshot.limits
                        metrics_reachable = True
                        current = data.get("current", {})
                        print(
                            f"[baseline] saturated={current.get('saturated')} "
                            f"core_cpu={current.get('core_cpu')}% (limit {server_limits.get('core_cpu')}%) "
                            f"db_cpu={current.get('db_cpu')}% "
                            f"db_latency={current.get('db_latency')}s (limit {server_limits.get('db_latency')}s)"
                        )
                        if current.get("saturated"):
                            print("[warn] Server is ALREADY saturated before starting the test.", file=sys.stderr)
                    else:
                        print(
                            f"[warn] metrics/json returned HTTP {mr.status_code}; "
                            "cannot reliably separate Manager saturation from HAProxy 429.",
                            file=sys.stderr,
                        )
                except httpx.HTTPError as exc:
                    print(
                        f"[warn] Cannot reach metrics/json ({exc}); "
                        "cannot reliably separate Manager saturation from HAProxy 429.",
                        file=sys.stderr,
                    )

                reg_limits = httpx.Limits(
                    max_connections=20,
                    max_keepalive_connections=10,
                    keepalive_expiry=5.0,
                )
                run_error: Exception | None = None
                async with httpx.AsyncClient(verify=verify, cert=admin_cert, limits=reg_limits) as reg_client:
                    crypto_ctx = await init_http_crypto(reg_client, base_url, args.project)
                    with ProcessPoolExecutor(
                        max_workers=http_workers,
                        initializer=_init_crypto_worker,
                        initargs=(
                            crypto_ctx.project,
                            crypto_ctx.server_pub_pem,
                            crypto_ctx.client_priv_pem,
                        ),
                    ) as shard_pool:
                        print()
                        for n in args.steps:
                            if stop_event.is_set():
                                print("[info] Interrupted, stopping ramp-up.")
                                break
                            try:
                                http_pool = await ensure_http_pool(
                                    reg_client, crypto_ctx, http_pool, n, base_url, args.fqdn
                                )
                                result = await run_http_step(
                                    http_pool[:n],
                                    shard_pool,
                                    http_workers,
                                    verify,
                                    metrics_client,
                                    args,
                                    base_url,
                                    metrics_url,
                                    availability_url,
                                    stop_event,
                                    admin_cert=admin_cert,
                                )
                            except Exception as exc:
                                run_error = exc
                                print(f"[error] Step N={n} aborted: {type(exc).__name__}: {exc}", file=sys.stderr)
                                break
                            results.append(result)
                            print_result(result, show_error=args.debug or result.outcome != "OK")
                            if result.outcome != "OK" and first_block is None:
                                first_block = result
                                if not args.continue_on_block:
                                    break
        finally:
            _executor = None

    print()
    if first_block is not None:
        print(
            f"Block first detected at N={first_block.concurrency}: {first_block.outcome} "
            f"(max_core_cpu={first_block.max_core_cpu:.1f}%, "
            f"max_db_cpu={first_block.max_db_cpu:.1f}%, "
            f"max_db_latency={first_block.max_db_latency:.3f}s, "
            f"sync_429={first_block.http_429_syncs}, avail_429={first_block.avail_429})"
        )
        if first_block.outcome == "RATE_LIMIT_429":
            print(
                "Tip: Manager did not report saturation. You hit a per-IP rate limit "
                "(HAProxy RATE_LIMIT or Django DRF AnonRateThrottle) because all virtual clients share one source IP."
            )
        elif first_block.outcome == "BLOCKED_429_UNKNOWN":
            print(
                "Tip: HTTP 429 was detected, but metrics/json was unreachable, so the source "
                "(Manager saturation vs rate limit) could not be determined."
            )
    elif results:
        print(f"No blocking triggered up to N={results[-1].concurrency}.")

    json_path, md_path = resolve_report_paths(args, timestamp_slug)
    if json_path is not None or md_path is not None:
        if any(res.snapshots for res in results):
            metrics_reachable = True
        if not server_limits:
            for res in results:
                for snap in res.snapshots:
                    if snap.limits:
                        server_limits = snap.limits
                        break
                if server_limits:
                    break
        report = build_report_data(
            args=args,
            results=results,
            first_block=first_block,
            baseline=baseline_snapshot,
            server_limits=server_limits,
            metrics_reachable=metrics_reachable,
            metrics_url=metrics_url,
            availability_url=availability_url,
            http_workers=http_workers,
            started_at=started_at,
            finished_at=datetime.now(timezone.utc).isoformat(),
            interrupted=stop_event.is_set() or run_error is not None,
        )
        write_reports(report, json_path, md_path)
    return 1 if run_error is not None else 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return asyncio.run(run_benchmark(args))
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
