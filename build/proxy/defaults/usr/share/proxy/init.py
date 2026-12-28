#!/usr/bin/python3

import os
import subprocess
from jinja2 import Template

# Configuration
FILECONFIG = "/etc/haproxy/haproxy.cfg"
FILECONFIG_TEMPLATE = "/etc/haproxy/haproxy.template"
with open(FILECONFIG_TEMPLATE, encoding="utf-8") as f:
    HAPROXY_TEMPLATE = f.read()

FQDN = os.environ["FQDN"]
STACK = os.environ["STACK"]
PORT_HTTP = os.environ.get("PORT_HTTP", "80")
PORT_HTTPS = int(os.environ["PORT_HTTPS"])
HTTPSMODE = os.environ["HTTPSMODE"]
MTLS = os.environ["MTLS"]
NETWORK_MNG = os.environ["NETWORK_MNG"]
NETWORK_MCP = os.environ.get("NETWORK_MCP", "127.0.0.1")
RATE_LIMIT = os.environ.get("RATE_LIMIT", "100")


def userlist_stack() -> str:
    with open(f"/run/secrets/{STACK}_superadmin_name", "r", encoding="utf-8") as f:
        username = f.read().strip()
    with open(f"/run/secrets/{STACK}_superadmin_pass", "r", encoding="utf-8") as f:
        password = f.read().rstrip("\r\n")

    result = subprocess.run(
        ["mkpasswd", "-m", "sha-512", "--stdin"],
        input=password,
        capture_output=True,
        text=True,
        check=True,
    )

    return f"    user {username} password {result.stdout}"


def config_haproxy():
    context = {
        "FQDN": FQDN,
        "STACK": STACK,
        "certbot": HTTPSMODE == "auto",
        "PORT_HTTP": PORT_HTTP,
        "PORT_HTTPS": PORT_HTTPS,
        "USERLIST_STACK": userlist_stack(),
        "NETWORK_MNG": NETWORK_MNG,
        "NETWORK_MCP": NETWORK_MCP,
        "MTLS": MTLS == "True",
        "RATE_LIMIT": RATE_LIMIT,
    }

    payload = {"haproxy.cfg": Template(HAPROXY_TEMPLATE).render(context)}
    with open(FILECONFIG, "w", encoding="utf-8") as f:
        f.write(payload["haproxy.cfg"])
        f.write("\n")


def render_error_pages():
    context = {"FQDN": FQDN}
    _path = "/etc/haproxy/errors-custom"
    _path_template = "/etc/haproxy/errors-custom/templates"
    for f_template in os.listdir(_path_template):
        _file = os.path.join(_path, os.path.basename(f_template))
        if _file.endswith(".http"):
            with open(
                os.path.join(_path_template, f_template), "r", encoding="utf-8"
            ) as f:
                content = f.read()
            with open(_file, "w", encoding="utf-8") as f:
                f.write(Template(content).render(context))
                f.write("\n")


render_error_pages()
config_haproxy()
