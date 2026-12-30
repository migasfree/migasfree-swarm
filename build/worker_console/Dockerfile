# https://github.com/mher/flower/tree/master

FROM python:alpine3.25

ARG TAG=latest

ENV TAG=${TAG}

COPY VERSION /VERSION

# Get latest root certificates
RUN apk upgrade --no-cache && \
    apk add --no-cache ca-certificates tzdata curl && \
    update-ca-certificates

# Install the required packages
RUN pip install --no-cache-dir redis flower packaging && \
    find /usr/local/lib/python*/site-packages -name "__pycache__" -type d -exec rm -rf {} +

# PYTHONUNBUFFERED: Force stdin, stdout and stderr to be totally unbuffered. (equivalent to `python -u`)
# PYTHONHASHSEED: Enable hash randomization (equivalent to `python -R`)
# PYTHONDONTWRITEBYTECODE: Do not write byte files to disk, since we maintain it as readonly. (equivalent to `python -B`)
ENV PYTHONUNBUFFERED=1 PYTHONHASHSEED=random PYTHONDONTWRITEBYTECODE=1

# Default port
EXPOSE 5555

ENV FLOWER_DATA_DIR=/data
ENV PYTHONPATH=${FLOWER_DATA_DIR}

WORKDIR $FLOWER_DATA_DIR

# Add a user with an explicit UID/GID and create necessary directories
RUN set -eux; \
    addgroup -g 890 flower; \
    adduser -u 890 -G flower flower -D; \
    mkdir -p "$FLOWER_DATA_DIR"; \
    chown flower:flower "$FLOWER_DATA_DIR"

COPY defaults/usr/bin /usr/bin
HEALTHCHECK --start-period=120s --interval=60s --timeout=3s CMD /usr/bin/healthcheck.sh || exit 1

COPY defaults/docker-entrypoint.sh /docker-entrypoint.sh

# Reverted: let entrypoint handle user switch after root-only tasks
# USER flower

ENTRYPOINT ["/docker-entrypoint.sh"]
