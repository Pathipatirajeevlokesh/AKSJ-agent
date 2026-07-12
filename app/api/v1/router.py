from fastapi import APIRouter

from app.api.v1.health import router as health_router
from app.api.v1.version import router as version_router
from app.core.settings import get_settings

api_v1_router = APIRouter(prefix=get_settings().api_v1_prefix)
api_v1_router.include_router(health_router)
api_v1_router.include_router(version_router)
