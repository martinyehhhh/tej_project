from fastapi import FastAPI

from app.api.v1 import router as api_router
from app.core.scheduler import register_scheduler
from config.settings import settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    application = FastAPI(title=settings.app_name, version="0.1.0")
    application.include_router(api_router, prefix="/api/v1")

    if settings.enable_scheduler:
        register_scheduler(application)

    return application


app = create_app()
