import fcntl
import json
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

from core.config import MGI_POOL_DIR

CATALOG_FILE_MODE = 0o644
CATALOG_OWNER_UID = 890
CATALOG_OWNER_GID = 890


def modify_catalog(
    mutator: Callable[[list[dict[str, Any]]], bool],
    *,
    require_exists: bool = False,
) -> Path:
    """
    Atomically read, mutate, and replace MGI_POOL_DIR/catalog.json under an
    exclusive advisory lock (fcntl.flock) to prevent lost updates or partial writes.

    The mutator receives the current catalog list and returns True if the file
    should be written back, or False to leave it unchanged.
    """
    pool_dir = Path(MGI_POOL_DIR)
    pool_dir.mkdir(parents=True, exist_ok=True)
    catalog_path = pool_dir / "catalog.json"
    lock_path = pool_dir / ".catalog.json.lock"

    with open(lock_path, "a+", encoding="utf-8") as lock_fh:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
        try:
            if require_exists and not catalog_path.exists():
                raise FileNotFoundError(str(catalog_path))

            catalog: list[dict[str, Any]] = []
            if catalog_path.exists():
                raw = json.loads(catalog_path.read_text(encoding="utf-8"))
                if not isinstance(raw, list):
                    raise ValueError("Catalog file has an invalid format (not a list)")
                catalog = raw

            if not mutator(catalog):
                return catalog_path

            fd, tmp_name = tempfile.mkstemp(
                prefix=".catalog.", suffix=".tmp", dir=str(pool_dir)
            )
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as tmp_fh:
                    json.dump(catalog, tmp_fh, indent=2, ensure_ascii=False)
                    tmp_fh.flush()
                    os.fsync(tmp_fh.fileno())
                os.chmod(tmp_name, CATALOG_FILE_MODE)
                os.chown(tmp_name, CATALOG_OWNER_UID, CATALOG_OWNER_GID)
                os.replace(tmp_name, catalog_path)
            except Exception:
                if os.path.exists(tmp_name):
                    os.unlink(tmp_name)
                raise
        finally:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)

    return catalog_path
