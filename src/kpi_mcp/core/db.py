from collections.abc import AsyncGenerator
from functools import lru_cache

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from kpi_mcp.core.config import get_settings


@lru_cache
def get_async_engine() -> AsyncEngine:
    """Create the engine lazily, so importing this module needs no database."""

    db_url = str(get_settings().database_url)

    return create_async_engine(
        url=db_url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        echo=False,
    )


@lru_cache
def get_async_sessionmaker() -> async_sessionmaker[AsyncSession]:
    """Create and return a cached async session factory"""

    return async_sessionmaker(
        bind=get_async_engine(), autoflush=False, expire_on_commit=False
    )


async def get_db_session() -> AsyncGenerator[AsyncSession]:
    """FastAPI dependency: one session per request."""

    async with get_async_sessionmaker()() as session:
        yield session


async def dispose_async_engine() -> None:
    """Dispose the cached engine and clear caches on shutdown."""

    if get_async_engine.cache_info().currsize > 0:
        await get_async_engine().dispose()
    get_async_engine.cache_clear()
    get_async_sessionmaker.cache_clear()
    get_settings.cache_clear()
