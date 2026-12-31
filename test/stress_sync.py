#!/usr/bin/env python3
"""Ramp-up stress test using real Migasfree Docker client containers.

Determines how many parallel ``migasfree`` client containers can synchronize
before either:
  - ``SATURATION``: Manager saturation gate triggers (``current.saturated == True``
    in ``/manager/v1/private/metrics/json`` and ``/availability/`` returns HTTP 429).
  - ``RATE_LIMIT_429``: A per-IP rate limit (HAProxy ``RATE_LIMIT`` or Django DRF
    ``AnonRateThrottle``) triggers HTTP 429 while the Manager itself is still
    healthy (``current.saturated == False``).

Note on HAProxy error pages:
  ``haproxy.template`` rewrites HTTP 429 bodies with ``errorfile 429``, so the
  script distinguishes Manager saturation from rate limiting using the Manager's
  ``metrics/json`` endpoint instead of parsing the 429 response body.

Note on Docker networking:
  Containers sharing the host NAT exit with the same source IP and will hit
  per-IP rate limits (HAProxy ``RATE_LIMIT=100/10s`` and DRF ``anon=100/min``).
  When running from a separate load-generator host, pass ``--ip-parent`` (with
  ``--ip-subnet``, ``--ip-gateway``, and ``--ip-range``) to automatically create
  an ``ipvlan`` (or ``macvlan``) network so every container uses its own LAN IP.
"""

from __future__ import annotations

import argparse
import asyncio
import functools
import json
import os
import re
import signal
import sys
import tempfile
import time
import uuid
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import docker
from docker.errors import APIError, ImageNotFound, NotFound
from docker.models.containers import Container
from docker.types import IPAMConfig, IPAMPool
import httpx

LABEL_ROLE = "migasfree.role"
LABEL_VALUE = "stress-test"
CONTAINER_PREFIX = "migasfree-stress-client-"
AUTO_NETWORK_NAME = "migasfree-stress-ipnet"
UUID_DIR = Path(tempfile.gettempdir()) / "migasfree-stress-uuids"

RE_429 = re.compile(r"\b429\b|too many requests|saturated", re.IGNORECASE)
RE_5XX = re.compile(r"\b50[0-4]\b|service unavailable|bad gateway|gateway timeout", re.IGNORECASE)
RE_CONN_ERR = re.compile(r"timed?\s*out|connection (?:refused|reset|error)|ssl error", re.IGNORECASE)


_executor: ThreadPoolExecutor | None = None
_worker_crypto_ctx: HttpCryptoContext | None = None


async def run_in_thread(func: Any, *args: Any, **kwargs: Any) -> Any:
    """Run blocking call in the dedicated thread pool (or default executor as fallback)."""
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


def default_client_image() -> str:
    version_file = Path(__file__).resolve().parent / "client5" / "VERSION"
    version = version_file.read_text(encoding="utf-8").strip() if version_file.exists() else "5.0-beta"
    return f"migasfree/client:{version}"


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
        description="Find how many parallel Migasfree Docker clients trigger sync blocking (429).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--fqdn",
        default=os.environ.get("FQDN", ""),
        help="Target Migasfree server FQDN (or set FQDN env var).",
    )
    parser.add_argument(
        "--mode",
        choices=("docker", "http"),
        default="docker",
        help=(
            "Load generator mode: 'docker' runs real migasfree client containers (default); "
            "'http' runs lightweight async HTTP clients in-process (requires jwcrypto, no Docker needed)."
        ),
    )
    parser.add_argument(
        "--project",
        default=os.environ.get("MIGASFREE_CLIENT_PROJECT", "acme"),
        help="MIGASFREE_CLIENT_PROJECT value passed to client containers.",
    )
    parser.add_argument(
        "--protocol",
        choices=("http", "https"),
        default="https",
        help="Protocol used by client containers and default URLs.",
    )
    parser.add_argument(
        "--image",
        default=default_client_image(),
        help="Docker image for test clients (built from test/client5/).",
    )
    parser.add_argument(
        "--network",
        default=None,
        help="Optional Docker network to attach stress containers to.",
    )
    parser.add_argument(
        "--add-host",
        action="append",
        default=[],
        metavar="HOST:IP",
        help="Add custom /etc/hosts entry inside client containers (repeatable, e.g. --add-host inv.org:192.168.1.100).",
    )
    parser.add_argument(
        "--ip-driver",
        choices=("ipvlan", "macvlan"),
        default="ipvlan",
        help="Docker network driver used when --ip-parent is set (ipvlan works on VMs/Wi-Fi; macvlan uses unique MACs).",
    )
    parser.add_argument(
        "--ip-parent",
        default=None,
        help="Parent host NIC (e.g. eth0, eno1) to auto-create a distinct-IP network for remote load generation.",
    )
    parser.add_argument(
        "--ip-subnet",
        default=None,
        help="Subnet CIDR for the distinct-IP network (e.g. 192.168.1.0/24). Required with --ip-parent.",
    )
    parser.add_argument(
        "--ip-gateway",
        default=None,
        help="Gateway IP for the distinct-IP network (e.g. 192.168.1.1). Required with --ip-parent.",
    )
    parser.add_argument(
        "--ip-range",
        default=None,
        help="Sub-CIDR pool reserved for stress containers (e.g. 192.168.1.128/25) to avoid LAN IP conflicts.",
    )
    parser.add_argument(
        "--keep-network",
        action="store_true",
        help="Keep the auto-created ipvlan/macvlan network after the test finishes.",
    )
    parser.add_argument(
        "--tz",
        default=os.environ.get("TZ", "Europe/Madrid"),
        help="Timezone env var for client containers.",
    )
    parser.add_argument(
        "--sync-cmd",
        default="migasfree sync",
        help="Command executed inside each client container to synchronize.",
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
        help="Seconds each client container sleeps between consecutive sync runs.",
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
        help="Path to CA certificate file for HTTPS polling.",
    )
    parser.add_argument(
        "--insecure",
        action="store_true",
        help="Disable TLS certificate verification for metrics/availability polling.",
    )
    parser.add_argument(
        "--no-verify-hostname",
        action="store_true",
        help=(
            "Set MIGASFREE_CLIENT_VERIFY_HOSTNAME=False in client containers "
            "(workaround when verify=False hits check_hostname ValueError in migasfree-client)."
        ),
    )
    parser.add_argument(
        "--admin-cert",
        default=None,
        help="Optional admin mTLS client certificate (PEM) for metrics/json when MTLS=true.",
    )
    parser.add_argument(
        "--admin-key",
        default=None,
        help="Optional admin mTLS client private key (PEM) for metrics/json when MTLS=true.",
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
        help="Skip calling /availability/ from each client container before syncing.",
    )
    parser.add_argument(
        "--warmup",
        action="store_true",
        help="Run one staggered sync per container before ramping up (separates registration from sync load).",
    )
    parser.add_argument(
        "--warmup-concurrency",
        type=int,
        default=3,
        help="Max parallel registrations during --warmup.",
    )
    parser.add_argument(
        "--keep-containers",
        action="store_true",
        help="Keep stress-test containers running after the script finishes.",
    )
    parser.add_argument(
        "--cleanup-only",
        action="store_true",
        help="Remove leftover containers labeled migasfree.role=stress-test and exit.",
    )
    parser.add_argument(
        "--continue-on-block",
        action="store_true",
        help="Run all steps instead of stopping at the first detected block.",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable MIGASFREE_CLIENT_DEBUG=True in client containers and print sample errors.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate Docker image and endpoints and print the plan without launching containers.",
    )
    parser.add_argument(
        "--full-client",
        action="store_true",
        help=(
            "Keep client local tasks enabled (UPLOAD_HARDWARE, MANAGE_DEVICES, AUTO_UPDATE_PACKAGES). "
            "Disabled by default to reduce load-generator CPU overhead."
        ),
    )
    return parser


def cleanup_containers(docker_client: docker.DockerClient, remove_auto_network: bool = False) -> int:
    containers = docker_client.containers.list(
        all=True,
        filters={"label": f"{LABEL_ROLE}={LABEL_VALUE}"},
    )
    removed = 0
    for container in containers:
        try:
            container.remove(force=True)
            removed += 1
        except (NotFound, APIError) as exc:
            print(f"[warn] Could not remove {container.name}: {exc}", file=sys.stderr)
    if remove_auto_network:
        try:
            net = docker_client.networks.get(AUTO_NETWORK_NAME)
            net.remove()
            print(f"[cleanup] Removed network '{AUTO_NETWORK_NAME}'.")
        except NotFound:
            pass
        except APIError as exc:
            print(f"[warn] Could not remove network '{AUTO_NETWORK_NAME}': {exc}", file=sys.stderr)
    if UUID_DIR.exists():
        for uuid_file in UUID_DIR.glob(f"{CONTAINER_PREFIX}*.uuid"):
            uuid_file.unlink(missing_ok=True)
        try:
            UUID_DIR.rmdir()
        except OSError:
            pass
    return removed


def ensure_ip_network(
    docker_client: docker.DockerClient,
    driver: str,
    parent: str,
    subnet: str,
    gateway: str,
    ip_range: str | None,
) -> str:
    """Create or reuse an ipvlan/macvlan Docker network so each container gets its own LAN IP."""
    try:
        docker_client.networks.get(AUTO_NETWORK_NAME)
        print(f"[network] Reusing existing network '{AUTO_NETWORK_NAME}'.")
        return AUTO_NETWORK_NAME
    except NotFound:
        pass

    options = {"parent": parent}
    if driver == "ipvlan":
        options["ipvlan_mode"] = "l2"

    pool_kwargs: dict[str, Any] = {"subnet": subnet, "gateway": gateway}
    if ip_range:
        pool_kwargs["iprange"] = ip_range

    ipam_config = IPAMConfig(pool_configs=[IPAMPool(**pool_kwargs)])
    docker_client.networks.create(
        name=AUTO_NETWORK_NAME,
        driver=driver,
        options=options,
        ipam=ipam_config,
        labels={LABEL_ROLE: LABEL_VALUE},
    )
    print(
        f"[network] Created {driver} network '{AUTO_NETWORK_NAME}' "
        f"(parent={parent}, subnet={subnet}, iprange={ip_range or subnet})."
    )
    return AUTO_NETWORK_NAME


def prepare_uuid_file(fqdn: str, container_name: str) -> tuple[Path, str]:
    """Create a deterministic per-container product_uuid file for bind mounting."""
    UUID_DIR.mkdir(parents=True, exist_ok=True)
    client_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{fqdn}.{container_name}")).upper()
    uuid_file = UUID_DIR / f"{container_name}.uuid"
    uuid_file.write_text(f"{client_uuid}\n", encoding="utf-8")
    uuid_file.chmod(0o644)
    return uuid_file, client_uuid


def ensure_container(
    docker_client: docker.DockerClient,
    index: int,
    image: str,
    fqdn: str,
    project: str,
    protocol: str,
    tz: str,
    network: str | None,
    extra_hosts: dict[str, str],
    debug: bool,
    no_verify_hostname: bool,
    full_client: bool,
) -> Container:
    name = f"{CONTAINER_PREFIX}{index:03d}"
    try:
        container = docker_client.containers.get(name)
        container.reload()
        if container.status != "running":
            container.start()
        return container
    except NotFound:
        pass

    uuid_file, _ = prepare_uuid_file(fqdn, name)

    env = {
        "TZ": tz,
        "MIGASFREE_CLIENT_SERVER": fqdn,
        "MIGASFREE_CLIENT_PROJECT": project,
        "MIGASFREE_CLIENT_PROTOCOL": protocol,
        "MIGASFREE_CLIENT_DEBUG": "True" if debug else "False",
        "USER": "root",
    }
    if not full_client:
        env["MIGASFREE_CLIENT_UPLOAD_HARDWARE"] = "False"
        env["MIGASFREE_CLIENT_MANAGE_DEVICES"] = "False"
        env["MIGASFREE_CLIENT_AUTO_UPDATE_PACKAGES"] = "False"
    if no_verify_hostname:
        env["MIGASFREE_CLIENT_VERIFY_HOSTNAME"] = "False"
    kwargs: dict[str, Any] = {
        "image": image,
        "name": name,
        "hostname": name,
        "command": ["sleep", "infinity"],
        "detach": True,
        "environment": env,
        "labels": {LABEL_ROLE: LABEL_VALUE},
        "volumes": {
            str(uuid_file): {"bind": "/sys/class/dmi/id/product_uuid", "mode": "ro"},
        },
    }
    if network:
        kwargs["network"] = network
    if extra_hosts:
        kwargs["extra_hosts"] = extra_hosts
    return docker_client.containers.run(**kwargs)


def parse_extra_hosts(entries: list[str]) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for entry in entries:
        if ":" not in entry:
            raise ValueError(f"Invalid --add-host value '{entry}', expected HOST:IP")
        host, ip = entry.split(":", 1)
        host = host.strip()
        ip = ip.strip()
        if not host or not ip:
            raise ValueError(f"Invalid --add-host value '{entry}', expected HOST:IP")
        mapping[host] = ip
    return mapping


async def ensure_pool(
    docker_client: docker.DockerClient,
    current_pool: list[Container],
    target_size: int,
    args: argparse.Namespace,
    extra_hosts: dict[str, str],
) -> list[Container]:
    if len(current_pool) >= target_size:
        return current_pool

    missing_indices = list(range(len(current_pool) + 1, target_size + 1))
    print(f"[pool] Starting {len(missing_indices)} client container(s) (total pool: {target_size})...")
    tasks = [
        run_in_thread(
            ensure_container,
            docker_client,
            idx,
            args.image,
            args.fqdn,
            args.project,
            args.protocol,
            args.tz,
            args.network,
            extra_hosts,
            args.debug,
            args.no_verify_hostname,
            args.full_client,
        )
        for idx in missing_indices
    ]
    new_containers = await asyncio.gather(*tasks)
    current_pool.extend(new_containers)
    return current_pool


def _format_exec_error(container_name: str, exit_code: int, text: str, max_chars: int = 1200) -> str:
    if len(text) > max_chars:
        half = max_chars // 2
        text = f"{text[:half]}\n... [truncated] ...\n{text[-half:]}"
    return f"{container_name} (rc={exit_code}): {text}"


def exec_sync_once(container: Container, sync_cmd: str) -> tuple[str, float, str | None]:
    t0 = time.monotonic()
    try:
        exit_code, output = container.exec_run(sync_cmd, demux=False)
        elapsed = time.monotonic() - t0
        text = output.decode("utf-8", errors="replace").strip() if output else ""
        if exit_code == 0:
            return "ok", elapsed, None
        if RE_429.search(text):
            return "http_429", elapsed, _format_exec_error(container.name, exit_code, text)
        if RE_5XX.search(text):
            return "http_5xx", elapsed, _format_exec_error(container.name, exit_code, text)
        if RE_CONN_ERR.search(text):
            return "conn_err", elapsed, _format_exec_error(container.name, exit_code, text)
        return f"rc_{exit_code}", elapsed, _format_exec_error(container.name, exit_code, text)
    except Exception as exc:
        elapsed = time.monotonic() - t0
        return "docker_err", elapsed, f"{container.name}: {type(exc).__name__}: {exc}"


async def warmup_pool(containers: list[Container], sync_cmd: str, max_parallel: int) -> None:
    print(f"[warmup] Running initial sync on {len(containers)} container(s) (max {max_parallel} in parallel)...")
    sem = asyncio.Semaphore(max(1, max_parallel))

    async def _run_one(container: Container) -> None:
        async with sem:
            status, elapsed, err = await run_in_thread(exec_sync_once, container, sync_cmd)
            if status != "ok":
                print(f"[warmup] {container.name}: {status} ({elapsed:.2f}s) {err or ''}", file=sys.stderr)

    await asyncio.gather(*(_run_one(c) for c in containers))


def check_availability_once(container: Container, availability_url: str, insecure: bool) -> int | str:
    """Call Manager /availability/ from inside the client container (no mTLS cert)."""
    cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "5", "-X", "POST"]
    if insecure:
        cmd.append("-k")
    cmd.append(availability_url)
    try:
        exit_code, output = container.exec_run(cmd, demux=False)
        code_text = output.decode("utf-8", errors="replace").strip() if output else ""
        if exit_code == 0 and code_text.isdigit():
            return int(code_text)
        return "error"
    except Exception:
        return "error"


def sync_attempt_once(
    container: Container,
    sync_cmd: str,
    availability_url: str | None,
    insecure: bool,
) -> tuple[int | str | None, str, float, str | None]:
    """Optionally check /availability/ from inside the container, then run sync_cmd."""
    t0 = time.monotonic()
    avail_code: int | str | None = None
    if availability_url:
        avail_code = check_availability_once(container, availability_url, insecure)
        if avail_code == 429:
            return avail_code, "http_429", time.monotonic() - t0, f"{container.name}: availability returned HTTP 429"

    status, elapsed, err = exec_sync_once(container, sync_cmd)
    return avail_code, status, time.monotonic() - t0 if availability_url else elapsed, err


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
                payload = mr.json()
                current = payload.get("current", {})
                snapshots.append(
                    MetricSnapshot(
                        ts=time.time(),
                        saturated=bool(current.get("saturated", False)),
                        core_cpu=float(current.get("core_cpu", 0.0)),
                        db_latency=float(current.get("db_latency", 0.0)),
                        db_cpu=float(current.get("db_cpu", 0.0)),
                        queued=int(current.get("queued", 0)),
                        attempts=int(current.get("attempts", 0)),
                        limits=payload.get("limits", {}),
                    )
                )
        except (httpx.HTTPError, ValueError):
            pass

        try:
            await asyncio.wait_for(stop_event.wait(), timeout=interval)
        except asyncio.TimeoutError:
            continue


async def client_worker(
    container: Container,
    sync_cmd: str,
    availability_url: str | None,
    insecure: bool,
    deadline: float,
    think_time: float,
    stop_event: asyncio.Event,
    stats: Counter,
    avail_stats: Counter,
    latencies: list[float],
    errors: list[str],
) -> None:
    while not stop_event.is_set() and time.monotonic() < deadline:
        avail_code, status, elapsed, err = await run_in_thread(
            sync_attempt_once,
            container,
            sync_cmd,
            availability_url,
            insecure,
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


async def run_step(
    containers: list[Container],
    metrics_client: httpx.AsyncClient,
    args: argparse.Namespace,
    metrics_url: str,
    availability_url: str,
    stop_event: asyncio.Event,
) -> StepResult:
    concurrency = len(containers)
    stats: Counter = Counter()
    avail_stats: Counter = Counter()
    latencies: list[float] = []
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
    workers = [
        asyncio.create_task(
            client_worker(
                container,
                args.sync_cmd,
                worker_availability_url,
                args.insecure,
                deadline,
                args.think_time,
                step_stop,
                stats,
                avail_stats,
                latencies,
                errors,
            )
        )
        for container in containers
    ]

    await asyncio.gather(*workers)
    elapsed_seconds = time.monotonic() - step_start
    step_stop.set()
    await poller
    bridge.cancel()
    await asyncio.gather(bridge, return_exceptions=True)

    metrics_seen = bool(snapshots)
    ever_saturated = any(s.saturated for s in snapshots)
    max_core_cpu = max((s.core_cpu for s in snapshots), default=0.0)
    max_db_latency = max((s.db_latency for s in snapshots), default=0.0)
    max_queued = max((s.queued for s in snapshots), default=0)
    avg_lat = (sum(latencies) / len(latencies)) if latencies else 0.0
    max_lat = max(latencies, default=0.0)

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
        avg_latency=avg_lat,
        max_latency=max_lat,
        max_core_cpu=max_core_cpu,
        max_db_latency=max_db_latency,
        max_queued=max_queued,
        ever_saturated=ever_saturated,
        outcome=outcome,
        elapsed_seconds=elapsed_seconds,
        sample_error=errors[0] if errors else None,
    )


def _load_jwcrypto() -> tuple[Any, Any, Any]:
    try:
        from jwcrypto import jwe, jwk, jws
    except ImportError as exc:
        raise RuntimeError(
            "HTTP mode requires the 'jwcrypto' package. Install it with: pip install jwcrypto"
        ) from exc
    return jwe, jwk, jws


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


@dataclass
class HttpClientState:
    index: int
    name: str
    uuid: str
    ip_address: str
    computer_id: int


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


async def _register_http_client(
    http_client: httpx.AsyncClient,
    ctx: HttpCryptoContext,
    base_url: str,
    fqdn: str,
    idx: int,
) -> HttpClientState:
    name = f"{CONTAINER_PREFIX}{idx:03d}"
    client_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{fqdn}.{name}")).upper()
    ip_address = f"192.0.2.{(idx % 250) + 1}"

    id_resp = await _http_safe_post(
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

    resp = await _http_safe_post(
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
) -> tuple[int | str | None, str, float, str | None]:
    t0 = time.monotonic()
    avail_code: int | str | None = None
    try:
        if availability_url:
            ar = await http_client.post(availability_url, timeout=10.0)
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
            resp = await _http_safe_post(
                http_client,
                ctx,
                f"{base_url}{path}",
                payload,
                inline_crypto=True,
            )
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
) -> None:
    while not stop_event.is_set() and time.monotonic() < deadline:
        avail_code, status, elapsed, err = await http_sync_attempt_once(
            http_client,
            ctx,
            client,
            base_url,
            availability_url,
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
) -> dict[str, Any]:
    """Run a shard of HTTP clients inside a dedicated process event loop and httpx pool."""
    if _worker_crypto_ctx is None:
        raise RuntimeError("HTTP shard crypto context not initialized")
    ctx = _worker_crypto_ctx

    async def _run() -> dict[str, Any]:
        stats: Counter = Counter()
        avail_stats: Counter = Counter()
        latencies: list[float] = []
        errors: list[str] = []
        step_stop = asyncio.Event()
        limits = httpx.Limits(
            max_connections=max(len(clients) * 2, 20),
            max_keepalive_connections=max(len(clients), 10),
        )
        async with httpx.AsyncClient(verify=verify, limits=limits) as http_client:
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
                    )
                )
                for client in clients
            ]
            await asyncio.gather(*workers)

        return {
            "stats": dict(stats),
            "avail_stats": dict(avail_stats),
            "lat_count": len(latencies),
            "lat_sum": sum(latencies),
            "lat_max": max(latencies, default=0.0),
            "errors": errors,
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
) -> StepResult:
    concurrency = len(clients)
    stats: Counter = Counter()
    avail_stats: Counter = Counter()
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
        )
        for shard in shards
    ]
    shard_results = await asyncio.gather(*shard_tasks)

    elapsed_seconds = time.monotonic() - step_start
    step_stop.set()
    await poller
    bridge.cancel()
    await asyncio.gather(bridge, return_exceptions=True)

    lat_count = 0
    lat_sum = 0.0
    max_lat = 0.0
    for sr in shard_results:
        stats.update(sr["stats"])
        avail_stats.update(sr["avail_stats"])
        lat_count += sr["lat_count"]
        lat_sum += sr["lat_sum"]
        if sr["lat_max"] > max_lat:
            max_lat = sr["lat_max"]
        if len(errors) < 5:
            errors.extend(sr["errors"][: 5 - len(errors)])

    metrics_seen = bool(snapshots)
    ever_saturated = any(s.saturated for s in snapshots)
    max_core_cpu = max((s.core_cpu for s in snapshots), default=0.0)
    max_db_latency = max((s.db_latency for s in snapshots), default=0.0)
    max_queued = max((s.queued for s in snapshots), default=0)
    avg_lat = (lat_sum / lat_count) if lat_count else 0.0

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
        avg_latency=avg_lat,
        max_latency=max_lat,
        max_core_cpu=max_core_cpu,
        max_db_latency=max_db_latency,
        max_queued=max_queued,
        ever_saturated=ever_saturated,
        outcome=outcome,
        elapsed_seconds=elapsed_seconds,
        sample_error=errors[0] if errors else None,
    )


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
    print(f"  Sync time    : avg {result.avg_latency:.2f}s | max {result.max_latency:.2f}s")
    print(
        f"  Server load  : core CPU {result.max_core_cpu:.1f}% | "
        f"DB latency {result.max_db_latency:.3f}s | "
        f"queue {result.max_queued} | saturated: {sat_text}"
    )
    if show_error and result.sample_error:
        print(f"  Sample error : {result.sample_error}")


async def run_benchmark(args: argparse.Namespace) -> int:
    if args.cleanup_only:
        docker_client = docker.from_env()
        removed = cleanup_containers(docker_client, remove_auto_network=True)
        print(f"[cleanup] Removed {removed} container(s).")
        return 0

    if not args.fqdn:
        print("Error: --fqdn is required (or export FQDN).", file=sys.stderr)
        return 2

    if bool(args.admin_cert) != bool(args.admin_key):
        print("Error: --admin-cert and --admin-key must be provided together.", file=sys.stderr)
        return 2

    if args.ip_parent and args.network:
        print("Error: use either --network or --ip-parent, not both.", file=sys.stderr)
        return 2

    if args.ip_parent and (not args.ip_subnet or not args.ip_gateway):
        print("Error: --ip-parent requires --ip-subnet and --ip-gateway.", file=sys.stderr)
        return 2

    base_url = f"{args.protocol}://{args.fqdn}"
    metrics_url = args.metrics_url or f"{base_url}/manager/v1/private/metrics/json"
    availability_url = args.availability_url or f"{base_url}/manager/v1/public/synchronizations/availability/"

    try:
        extra_hosts = parse_extra_hosts(args.add_host)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    verify: bool | str = False if args.insecure else (args.ca_cert or True)
    admin_cert = (args.admin_cert, args.admin_key) if args.admin_cert else None

    docker_client: docker.DockerClient | None = None
    if args.mode == "docker":
        docker_client = docker.from_env()
        try:
            docker_client.images.get(args.image)
        except ImageNotFound:
            print(
                f"Error: Docker image '{args.image}' not found locally.\n"
                "Build it first from test/client5/ (e.g. prepare ca.crt and run docker build).",
                file=sys.stderr,
            )
            return 2
    else:
        try:
            _load_jwcrypto()
        except RuntimeError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2

    print(f"Target FQDN     : {args.fqdn} ({args.protocol})")
    print(f"Mode            : {args.mode}")
    if args.mode == "docker":
        print(f"Client image    : {args.image}")
        print(f"Sync command    : {args.sync_cmd}")
    print(f"Steps           : {args.steps} ({args.step_duration}s each, think-time={args.think_time}s)")
    if args.mode == "docker":
        if args.ip_parent:
            print(
                f"Client network  : {args.ip_driver} on {args.ip_parent} "
                f"(subnet={args.ip_subnet}, gw={args.ip_gateway}, iprange={args.ip_range or args.ip_subnet})"
            )
        elif args.network:
            print(f"Client network  : {args.network}")
    print(f"Metrics URL     : {metrics_url}")
    print(f"Availability URL: {availability_url}")
    if args.step_duration <= 15:
        print("[warn] --step-duration <= 15s may finish before Manager refreshes metrics (default 15s).")

    if args.dry_run:
        print("[dry-run] Checking metrics & availability endpoints...")
        async with httpx.AsyncClient(verify=verify, cert=admin_cert) as metrics_client:
            async with httpx.AsyncClient(verify=verify) as avail_client:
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

    pool: list[Container] = []
    http_pool: list[HttpClientState] = []
    results: list[StepResult] = []
    first_block: StepResult | None = None
    created_auto_network = False

    if args.mode == "docker" and args.ip_parent and docker_client is not None:
        args.network = ensure_ip_network(
            docker_client,
            args.ip_driver,
            args.ip_parent,
            args.ip_subnet,
            args.ip_gateway,
            args.ip_range,
        )
        created_auto_network = True

    global _executor
    if args.mode == "http":
        max_workers = max(16, (os.cpu_count() or 1) * 2)
    else:
        max_workers = max(max(args.steps), args.warmup_concurrency, 16)
    print(f"Thread pool     : {max_workers} workers")

    with ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="stress") as executor:
        _executor = executor
        try:
            async with httpx.AsyncClient(verify=verify, cert=admin_cert) as metrics_client:
                # Baseline check before launching load
                try:
                    mr = await metrics_client.get(metrics_url, timeout=5.0)
                    if mr.status_code == 200:
                        data = mr.json()
                        current = data.get("current", {})
                        limits = data.get("limits", {})
                        print(
                            f"[baseline] saturated={current.get('saturated')} "
                            f"core_cpu={current.get('core_cpu')}% (limit {limits.get('core_cpu')}%) "
                            f"db_latency={current.get('db_latency')}s (limit {limits.get('db_latency')}s)"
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

                if args.mode == "http":
                    http_workers = min(max(args.steps), max(1, os.cpu_count() or 1))
                    print(f"HTTP workers    : {http_workers} processes (sharded event loops + local RSA)")
                    reg_limits = httpx.Limits(max_connections=20, max_keepalive_connections=10)
                    async with httpx.AsyncClient(verify=verify, limits=reg_limits) as reg_client:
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
                                )
                                results.append(result)
                                print_result(result, show_error=args.debug or result.outcome != "OK")
                                if result.outcome != "OK" and first_block is None:
                                    first_block = result
                                    if not args.continue_on_block:
                                        break
                else:
                    assert docker_client is not None
                    try:
                        print()
                        for n in args.steps:
                            if stop_event.is_set():
                                print("[info] Interrupted, stopping ramp-up.")
                                break

                            prev_len = len(pool)
                            pool = await ensure_pool(docker_client, pool, n, args, extra_hosts)
                            if args.warmup and len(pool) > prev_len:
                                await warmup_pool(pool[prev_len:], args.sync_cmd, args.warmup_concurrency)

                            result = await run_step(
                                pool[:n],
                                metrics_client,
                                args,
                                metrics_url,
                                availability_url,
                                stop_event,
                            )
                            results.append(result)
                            print_result(result, show_error=args.debug or result.outcome != "OK")

                            if result.outcome != "OK" and first_block is None:
                                first_block = result
                                if not args.continue_on_block:
                                    break
                    finally:
                        if not args.keep_containers:
                            remove_net = created_auto_network and not args.keep_network
                            removed = cleanup_containers(docker_client, remove_auto_network=remove_net)
                            print(f"\n[cleanup] Removed {removed} container(s).")
                        else:
                            print(
                                f"\n[info] Kept {len(pool)} container(s) running. "
                                "Run with --cleanup-only to remove them later."
                            )
        finally:
            _executor = None

    print()
    if first_block is not None:
        print(
            f"Block first detected at N={first_block.concurrency}: {first_block.outcome} "
            f"(max_core_cpu={first_block.max_core_cpu:.1f}%, "
            f"max_db_latency={first_block.max_db_latency:.3f}s, "
            f"sync_429={first_block.http_429_syncs}, avail_429={first_block.avail_429})"
        )
        if first_block.outcome == "RATE_LIMIT_429":
            print(
                "Tip: Manager did not report saturation. You hit a per-IP rate limit "
                "(HAProxy RATE_LIMIT or Django DRF AnonRateThrottle). Use --ip-parent "
                "on a separate machine so each container gets its own LAN IP."
            )
        elif first_block.outcome == "BLOCKED_429_UNKNOWN":
            print(
                "Tip: HTTP 429 was detected, but metrics/json was unreachable, so the source "
                "(Manager saturation vs rate limit) could not be determined."
            )
    elif results:
        print(f"No blocking triggered up to N={results[-1].concurrency}.")
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return asyncio.run(run_benchmark(args))
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
