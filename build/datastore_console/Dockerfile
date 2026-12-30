FROM redis/redisinsight:3.12.0
LABEL maintainer="Alberto Gacías <alberto@migasfree.org>"

ARG TAG=latest

ENV TAG=${TAG}

COPY VERSION /VERSION

ENV RUNTIME_DEPENDS="tzdata curl"

USER root

RUN apk --no-cache upgrade && \
    apk add --update --no-cache $RUNTIME_DEPENDS && \
    # explicity set uid/gid (890) to user node
    sed -i "s/node:x:[0-9]\+:[0-9]\+:/node:x:890:890:/" /etc/passwd && \
    sed -i "s/node:x:[0-9]\+:/node:x:890:/" /etc/group

COPY defaults/docker-entrypoint.sh /docker-entrypoint.sh

COPY defaults/usr/bin /usr/bin


HEALTHCHECK --start-period=120s --interval=60s --timeout=3s CMD /usr/bin/healthcheck.sh || exit 1

# Reverted: let entrypoint handle user switch after root-only tasks
# USER node

ENTRYPOINT ["/docker-entrypoint.sh"]
