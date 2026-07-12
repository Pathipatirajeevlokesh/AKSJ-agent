from fastapi import APIRouter, Depends

from app.core.dependencies import get_app_settings
from app.core.settings import Settings

router = APIRouter(tags=["system"])


@router.get("/version", summary="Application version")
async def version(settings: Settings = Depends(get_app_settings)) -> dict[str, str]:
    return {
        "name": settings.app_name,
        "version": settings.app_version,
    }
