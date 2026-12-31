#!/bin/sh

. /usr/bin/common.sh
set_tz

load_secret "${STACK}_superadmin_pass" "SUPERADMIN_PASS"
REDIS_URL="redis://default:${SUPERADMIN_PASS}@datastore:6379/0"
export REDIS_URL
export POSTGRES_PASSWORD="${SUPERADMIN_PASS}"

set -e

# start_message (manager starts really early, send_message might fail if wait_for_service is not called first, but let's try)
start_message

/usr/bin/create_local_ca.sh "${STACK}"

wait_for_service "datastore" "6379"

show_banner "Uvicorn: $(uvicorn --version)"

/usr/sbin/crond &
/usr/bin/renew_crl

# send_message ""

# Raise soft open-file limit (default 1024 is exhausted under concurrent bursts)
ulimit -n 65536 2>/dev/null || true

uvicorn main:app --host "0.0.0.0" --port 8080 --log-level info
