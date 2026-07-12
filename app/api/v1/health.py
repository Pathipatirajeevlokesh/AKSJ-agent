from fastapi import APIRouter, Depends

from app.core.dependencies import get_app_settings
from app.core.settings import Settings

router = APIRouter(tags=["system"])


@router.get("/health", summary="Health check")
async def health(settings: Settings = Depends(get_app_settings)) -> dict[str, str]:
    return {
        "status": "ok",
        "service": settings.app_name,
        "environment": settings.app_env,
    }
