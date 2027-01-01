#!/bin/bash
set -e

. /usr/bin/common.sh
set_tz

if [ -n "${POSTGRES_PASSWORD_FILE:-}" ]; then
    load_secret "$(basename "$POSTGRES_PASSWORD_FILE")" "DB_PASSWORD"
fi

if [ -n "${MCP_RO_PASSWORD_FILE:-}" ]; then
    load_secret "$(basename "$MCP_RO_PASSWORD_FILE")" "MCP_RO_PASSWORD"
fi

if [ -z "${POSTGRES_USER:-}" ] || [ -z "${DB_PASSWORD:-}" ]; then
    echo "ERROR: POSTGRES_USER and database password secret are required." >&2
    exit 1
fi

POSTGRES_PORT="${POSTGRES_PORT:-5432}"
PGBOUNCER_BACKEND_HOST="${PGBOUNCER_BACKEND_HOST:-pgpool}"
PGBOUNCER_BACKEND_PORT="${PGBOUNCER_BACKEND_PORT:-$POSTGRES_PORT}"
PGBOUNCER_POOL_MODE="${PGBOUNCER_POOL_MODE:-transaction}"
PGBOUNCER_AUTH_TYPE="${PGBOUNCER_AUTH_TYPE:-scram-sha-256}"
PGBOUNCER_MAX_CLIENT_CONN="${PGBOUNCER_MAX_CLIENT_CONN:-2000}"
PGBOUNCER_DEFAULT_POOL_SIZE="${PGBOUNCER_DEFAULT_POOL_SIZE:-60}"
PGBOUNCER_MIN_POOL_SIZE="${PGBOUNCER_MIN_POOL_SIZE:-10}"
PGBOUNCER_RESERVE_POOL_SIZE="${PGBOUNCER_RESERVE_POOL_SIZE:-20}"
PGBOUNCER_RESERVE_POOL_TIMEOUT="${PGBOUNCER_RESERVE_POOL_TIMEOUT:-2}"
PGBOUNCER_MAX_DB_CONNECTIONS="${PGBOUNCER_MAX_DB_CONNECTIONS:-100}"
PGBOUNCER_SERVER_IDLE_TIMEOUT="${PGBOUNCER_SERVER_IDLE_TIMEOUT:-300}"
PGBOUNCER_SERVER_LIFETIME="${PGBOUNCER_SERVER_LIFETIME:-3600}"
PGBOUNCER_CLIENT_IDLE_TIMEOUT="${PGBOUNCER_CLIENT_IDLE_TIMEOUT:-120}"

escape_userlist() {
    printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g'
}

mkdir -p /etc/pgbouncer /var/run/pgbouncer

# Write userlist.txt with secrets loaded at runtime (never logged)
{
    printf '"%s" "%s"\n' "$(escape_userlist "$POSTGRES_USER")" "$(escape_userlist "$DB_PASSWORD")"
    if [ -n "${MCP_RO_USER:-}" ] && [ -n "${MCP_RO_PASSWORD:-}" ]; then
        printf '"%s" "%s"\n' "$(escape_userlist "$MCP_RO_USER")" "$(escape_userlist "$MCP_RO_PASSWORD")"
    fi
} > /etc/pgbouncer/userlist.txt

cat <<EOF > /etc/pgbouncer/pgbouncer.ini
[databases]
* = host=${PGBOUNCER_BACKEND_HOST} port=${PGBOUNCER_BACKEND_PORT}

[pgbouncer]
listen_addr = 0.0.0.0
listen_port = ${POSTGRES_PORT}
auth_type = ${PGBOUNCER_AUTH_TYPE}
auth_file = /etc/pgbouncer/userlist.txt
admin_users = ${POSTGRES_USER}
stats_users = ${POSTGRES_USER}

pool_mode = ${PGBOUNCER_POOL_MODE}
max_client_conn = ${PGBOUNCER_MAX_CLIENT_CONN}
default_pool_size = ${PGBOUNCER_DEFAULT_POOL_SIZE}
min_pool_size = ${PGBOUNCER_MIN_POOL_SIZE}
reserve_pool_size = ${PGBOUNCER_RESERVE_POOL_SIZE}
reserve_pool_timeout = ${PGBOUNCER_RESERVE_POOL_TIMEOUT}
max_db_connections = ${PGBOUNCER_MAX_DB_CONNECTIONS}
server_idle_timeout = ${PGBOUNCER_SERVER_IDLE_TIMEOUT}
server_lifetime = ${PGBOUNCER_SERVER_LIFETIME}
client_idle_timeout = ${PGBOUNCER_CLIENT_IDLE_TIMEOUT}
server_reset_query =
server_reset_query_always = 0
ignore_startup_parameters = extra_float_digits,options

log_connections = 0
log_disconnections = 0
log_pooler_errors = 1
stats_period = 60
pidfile = /var/run/pgbouncer/pgbouncer.pid
unix_socket_dir = /var/run/pgbouncer
EOF

chown -R postgres:postgres /etc/pgbouncer /var/run/pgbouncer
chmod 600 /etc/pgbouncer/userlist.txt
chmod 640 /etc/pgbouncer/pgbouncer.ini

start_message
show_banner "PgBouncer ${PGBOUNCER_POOL_MODE} -> ${PGBOUNCER_BACKEND_HOST}:${PGBOUNCER_BACKEND_PORT} (pool=${PGBOUNCER_DEFAULT_POOL_SIZE}, max_db=${PGBOUNCER_MAX_DB_CONNECTIONS})"
wait_for_service "$PGBOUNCER_BACKEND_HOST" "$PGBOUNCER_BACKEND_PORT"

ulimit -n 65536 2>/dev/null || true
exec pgbouncer -u postgres /etc/pgbouncer/pgbouncer.ini
