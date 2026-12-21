from mcp.server import MCPServer
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from kpi_mcp.mcp.tools import kpi


def register_tools(mcp: MCPServer, session_factory: async_sessionmaker[AsyncSession]) -> None:
    """Register tools with the MCP server."""

    kpi.register(mcp, session_factory)
    # dataset.register(mcp, session_factory)  ← one line per new topic
