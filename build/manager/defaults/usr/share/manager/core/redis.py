import os
import threading

import redis
from core.config import REDIS_URL

_pool_lock = threading.Lock()
_redis_pool = None


def _get_redis_pool():
    global _redis_pool
    if _redis_pool is None:
        with _pool_lock:
            if _redis_pool is None:
                max_connections = int(os.environ.get("REDIS_MAX_CONNECTIONS", "128"))
                _redis_pool = redis.ConnectionPool.from_url(
                    REDIS_URL,
                    max_connections=max_connections,
                    decode_responses=True,
                    socket_timeout=15,
                    socket_connect_timeout=5,
                    socket_keepalive=True,
                )
    return _redis_pool


def get_redis_connection():
    """
    Get a Redis client backed by a shared ConnectionPool.
    Avoids creating a new pool and TCP socket per request while keeping TCP
    keepalive and socket timeouts suited for Docker Swarm networks.
    """
    return redis.Redis(connection_pool=_get_redis_pool())


def append_task_log(prefix: str, task_id: str, line: str, con=None):
    """
    Append a log line to a task-specific Redis list with a 24-hour TTL.
    """
    try:
        if con is None:
            con = get_redis_connection()
        key = f"{prefix}{task_id}:logs"
        con.rpush(key, line)
        con.expire(key, 86400)
    except Exception:
        # Avoid breaking the build worker if Redis logging fails
        pass

