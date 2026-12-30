#!/bin/sh
set -e

. /usr/bin/common.sh
export MIGASFREE_SECRET_DIR=/var/run/secrets

cron_init() {
    if [ -z "$BACKUP_CRON" ]
    then
        BACKUP_CRON="0 0 * * *"
    fi
    CRON=$(echo "$BACKUP_CRON" | tr -d "'") # remove single quote
    echo "$CRON /usr/bin/backup" > /tmp/cron
    crontab /tmp/cron
    rm /tmp/cron

    crond -l 2 -f > /dev/stdout 2> /dev/stderr &
}

start_message

set_tz
cron_init

# first arg is `-f` or `--some-option`
# or first arg is `something.conf`
if [ "${1#-}" != "$1" ] || [ "${1%.conf}" != "$1" ]
then
    set -- redis-server "$@"
fi

# allow the container to be started with `--user`
if [ "$1" = 'redis-server' ] && [ "$(id -u)" = '0' ]
then
    find . \! -user redis -exec chown redis '{}' +
    exec /bin/setpriv --reuid redis --regid redis --clear-groups "$0" "$@"
fi

show_banner "$(redis-server -v)"

send_message ""

redis-server --requirepass "$(cat "${MIGASFREE_SECRET_DIR}/${STACK}_superadmin_pass")" --protected-mode yes  --appendonly yes

send_message "rebooting"
sleep 1
