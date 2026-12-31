FROM ubuntu:jammy
LABEL maintainer="Alberto Gacías <alberto@migasfree.org>"

ENV TERM=xterm \
    DEBIAN_FRONTEND=noninteractive

RUN apt update && \
    apt-get install -y --no-install-recommends curl git ca-certificates python3-pip python3-netifaces python3-magic python3-distro python3-stdeb python3-jwcrypto gnupg2 iproute2 pciutils lshw jq nano

RUN git clone https://github.com/migasfree/migasfree-client.git && \
    cd /migasfree-client && \
    git checkout REST-API

RUN cd /migasfree-client && \
    pip3 install --no-cache-dir --upgrade pip setuptools && \
    pip3 install --no-cache-dir .

RUN mv /etc/apt/sources.list /etc/apt/sources.list.back

# CA
# ==
COPY defaults/usr/share/ca-certificates/ca.crt /usr/share/ca-certificates/ca.crt

RUN ln -s /usr/share/ca-certificates/ca.crt /usr/local/share/ca-certificates/ca.crt && \
    update-ca-certificates -f
