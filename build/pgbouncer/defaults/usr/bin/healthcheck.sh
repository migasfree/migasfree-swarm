#!/bin/sh
PORT="${POSTGRES_PORT:-5432}"
USER="${POSTGRES_USER:-postgres}"
DB="${POSTGRES_DB:-migasfree}"

if ! pgrep -x pgbouncer > /dev/null 2>&1; then
    echo "PgBouncer process not found"
    exit 1
fi

if ! pg_isready -h 127.0.0.1 -p "$PORT" -U "$USER" -d "$DB" -q; then
    echo "PgBouncer is not accepting connections on port $PORT"
    exit 1
fi
