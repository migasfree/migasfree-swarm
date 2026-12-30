import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
)
logging.getLogger("sse_starlette.sse").setLevel(logging.INFO)
logging.getLogger("redis").setLevel(logging.WARNING)
logging.getLogger("redis.asyncio").setLevel(logging.WARNING)
logging.getLogger("redis.connection").setLevel(logging.WARNING)
logging.getLogger("redis.client").setLevel(logging.WARNING)
logging.getLogger("websockets").setLevel(logging.WARNING)
logging.getLogger("websockets.client").setLevel(logging.WARNING)
logging.getLogger("docker").setLevel(logging.WARNING)
logging.getLogger("docker.utils.config").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)

from jinja2 import Template
from datetime import datetime, timezone

from fastapi import FastAPI, Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from core.config import ROOT_PATH
from routers import (
    admin,
    computer,
    crl,
    ca,
    auth,
    status,
    extensions,
    tunnel,
    availability,
    metrics,
    mgi_build,
    mgi_templates,
    mcs_build,
    upgrade,
)
from routers.status import lifespan


class HealthCheckFilter(logging.Filter):
    def filter(self, record):
        return "/manager/v1/internal/health" not in record.getMessage()


logging.getLogger("uvicorn.access").addFilter(HealthCheckFilter())
logger = logging.getLogger(__name__)


app = FastAPI(
    lifespan=lifespan,
    openapi_url=None,
    docs_url=None,
    redoc_url=None,
)

api_app = FastAPI(
    title="Migasfree Manager API",
    version="1.0.0",
    description="API for Migasfree Manager",
)

api_app.mount("/static", StaticFiles(directory="static"), name="manager-static")

api_app.include_router(auth.router_private)
api_app.include_router(admin.router_public)
api_app.include_router(admin.router_private)
api_app.include_router(computer.router_public)
api_app.include_router(computer.router_private)
api_app.include_router(crl.router_public)
api_app.include_router(ca.router_public)
api_app.include_router(status.router)
api_app.include_router(status.router_internal)
api_app.include_router(status.router_private)
api_app.include_router(status.router_public)
api_app.include_router(extensions.router_private)
api_app.include_router(tunnel.router)
api_app.include_router(availability.router)
api_app.include_router(metrics.router_private)
api_app.include_router(mgi_build.router)
api_app.include_router(mcs_build.router)
api_app.include_router(mgi_templates.router)
api_app.include_router(upgrade.router_private)


@api_app.get("/v1/internal/health", tags=["status"])
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/favicon.ico", include_in_schema=False)
@api_app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("static/img/manager.svg")


@api_app.get("/", tags=["root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Migasfree Manager API",
        "docs": f"{ROOT_PATH}/docs",
        "health": f"{ROOT_PATH}/v1/internal/health",
    }


@api_app.get("/manifest")
async def manifest():
    """Cache manifest"""
    template = """CACHE MANIFEST
/manager/v1/private/status
/manager/static/*
    """
    content = Template(template).render({})

    return Response(content=content, media_type="text/cache-manifest")


app.mount(ROOT_PATH, api_app)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
