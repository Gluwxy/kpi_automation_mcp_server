from mcp.server import MCPServer
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from kpi_mcp.mcp import tools


def register_all(mcp: MCPServer, session_factory: async_sessionmaker[AsyncSession]) -> None:
    """Register prompts, tools and resources with the MCP Server."""

    tools.register_tools(mcp, session_factory)
