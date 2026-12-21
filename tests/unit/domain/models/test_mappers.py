from sqlalchemy.orm import configure_mappers

import kpi_mcp.domain.models  # noqa: F401


def test_configure_mappers() -> None:
    """Ensure all ORM mappers configure without relationship or mapping errors."""
    configure_mappers()
