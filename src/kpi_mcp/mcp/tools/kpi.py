from mcp.server import MCPServer
from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.core.db import async_sessionmaker


def register(mcp: MCPServer, session_factory: async_sessionmaker[AsyncSession]):
    """Register KPI tools."""

    @mcp.tool
    async def create_kpi(name: str, target: float) -> str:
        async with session_factory as session:
            ...
