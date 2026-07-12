from collections.abc import AsyncIterator

from app.core.settings import Settings, get_settings
from app.db.session import get_session_maker
from sqlalchemy.ext.asyncio import AsyncSession


def get_app_settings() -> Settings:
    return get_settings()


async def get_db_session() -> AsyncIterator[AsyncSession]:
    session_maker = get_session_maker()
    async with session_maker() as session:
        yield session
