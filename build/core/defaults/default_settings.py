from copy import deepcopy as _deepcopy
import os
from urllib.parse import quote

from migasfree.settings.base import REST_FRAMEWORK as _base_rest_framework


def get_secret_pass():
    password = ""
    with open(f"/run/secrets/{os.environ['STACK']}_superadmin_pass", "r", encoding="utf-8") as f:
        password = f.read().strip()

    return password


SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"

CSRF_TRUSTED_ORIGINS = [f"https://{os.environ['FQDN']}"]
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
CSRF_USE_SESSIONS = True

ALLOWED_HOSTS = [
    os.environ["FQDN"],
    "localhost",
    "127.0.0.1",
    "core",
    f"{os.environ['STACK']}_core",
]


CORS_ORIGIN_ALLOW_ALL = False
CORS_ALLOWED_ORIGINS = [
    f"https://{os.environ['FQDN']}",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql_psycopg2",
        "NAME": os.environ["POSTGRES_DB"],
        "USER": os.environ["POSTGRES_USER"],
        "PASSWORD": get_secret_pass(),
        "HOST": os.environ["POSTGRES_HOST"],
        "PORT": os.environ["POSTGRES_PORT"],
        "CONN_MAX_AGE": int(os.environ.get("POSTGRES_CONN_MAX_AGE", "0")),
        "CONN_HEALTH_CHECKS": os.environ.get("POSTGRES_CONN_HEALTH_CHECKS", "False").lower()
        in ("1", "true", "yes"),
        "DISABLE_SERVER_SIDE_CURSORS": os.environ.get(
            "POSTGRES_DISABLE_SERVER_SIDE_CURSORS",
            str(os.environ.get("POSTGRES_HOST") == "pgbouncer"),
        ).lower()
        in ("1", "true", "yes"),
    }
}

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {"format": "%(levelname)s %(asctime)s %(module)s %(process)d %(thread)d %(message)s"},
        "simple": {"format": "%(levelname)s %(message)s"},
    },
    "handlers": {
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "loggers": {
        "migasfree": {
            "handlers": ["console"],
            "level": "INFO",
        }
    },
    "root": {"level": "INFO", "handlers": ["console"]},
}

# DATASTORE
# =========
REDIS_HOST = "datastore"
REDIS_PORT = 6379
REDIS_DB = 0
BROKER_URL = f"redis://default:{quote(get_secret_pass(), safe='')}@{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"
CELERY_BROKER_URL = BROKER_URL
CELERY_RESULT_BACKEND = BROKER_URL
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": BROKER_URL,
        "OPTIONS": {
            "PASSWORD": get_secret_pass(),
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
    }
}

CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [
                {
                    "host": REDIS_HOST,
                    "port": REDIS_PORT,
                    "password": get_secret_pass(),
                    "socket_timeout": None,
                    "socket_connect_timeout": 5,
                }
            ]
        },
    }
}

# NECESSARY FOR SWAGGER AND REST-FRAMEWORK
# Setup support for proxy headers
# SWAGGER_SETTINGS['DEFAULT_INFO'] = 'import.path.to.urls.api_info'
USE_X_FORWARDED_HOST = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

DEBUG = False

# e-mail config
EMAIL_USE_TLS = True
EMAIL_HOST = "webmail.mydomain.es"
EMAIL_PORT = 25
EMAIL_HOST_USER = "myuser"
EMAIL_HOST_PASSWORD = ""
DEFAULT_FROM_EMAIL = "migasfree-server <noreply@mydomain.es>"
ADMINS = [
    ("mymame", "myuser@mydomain.es"),
]

MEDIA_URL = "/public/"


# ==================
# MIGASFREE SETTINGS
# ==================

MIGASFREE_TMP_DIR = "/var/lib/migasfree-backend/tmp"
MIGASFREE_SECRET_DIR = "/var/run/secrets"

MIGASFREE_EXTERNAL_ACTIONS = {
    "computer": {
        "ping": {"title": "PING", "description": "check connectivity"},
        "ssh": {"title": "SSH", "description": "remote control via ssh"},
        "vnc": {"title": "VNC", "description": "remote control vnc", "many": False},
        "sync": {"title": "SYNC", "description": "ssh -> run client synchronization"},
        "install": {
            "title": "INSTALL",
            "description": "ssh -> install a package",
            "related": ["deployment", "computer"],
        },
    },
    "error": {
        "clean": {"title": "delete", "description": "delete errors"},
    },
}

MIGASFREE_ORGANIZATION = "ACME"
MIGASFREE_HELP_DESK = "Help Desk: 555 555 555"
# MIGASFREE_COMPUTER_SEARCH_FIELDS = ('name', 'id', 'ip_address', 'forwarded_ip_address')

MIGASFREE_NOTIFY_NEW_COMPUTER = True
MIGASFREE_NOTIFY_CHANGE_UUID = False
MIGASFREE_NOTIFY_CHANGE_NAME = False
MIGASFREE_NOTIFY_CHANGE_IP = False

MAX_FILE_SIZE = 1024 * 1024 * 1024  # 1 GiB

MIGASFREE_NUM_PROXIES = 1

# Security defaults (already enforced in migasfree.settings.migasfree; override here if needed)
# MIGASFREE_AUTOREGISTER = True
# MIGASFREE_ALLOW_PROJECT_AUTOCREATE = False
# MIGASFREE_AUTOREGISTER_ALLOWED_NETWORKS = []
# MIGASFREE_ALERTS_WS_REQUIRE_AUTH = True

# ==============
# REST FRAMEWORK
# ==============

# Clone base REST_FRAMEWORK so we only override DEFAULT_THROTTLE_RATES and keep
# NUM_PROXIES in sync without duplicating auth/permission/pagination settings
REST_FRAMEWORK = _deepcopy(_base_rest_framework)
REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"] = {
    **REST_FRAMEWORK.get("DEFAULT_THROTTLE_RATES", {}),
    "anon": "600/minute",
    "user": "15000/minute",
    "project_keys": "600/minute",
}
REST_FRAMEWORK["NUM_PROXIES"] = MIGASFREE_NUM_PROXIES
