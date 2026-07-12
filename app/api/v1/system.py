from fastapi import APIRouter

from app.config.settings import get_settings
from app.core.constants import HEALTH_PATH, VERSION_PATH
from app.schemas.responses import HealthResponse, VersionResponse

router = APIRouter()
settings = get_settings()


@router.get(HEALTH_PATH, response_model=HealthResponse, summary="Service health check")
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get(VERSION_PATH, response_model=VersionResponse, summary="Service version")
async def version() -> VersionResponse:
    return VersionResponse(version=settings.app_version, environment=settings.app_env)
