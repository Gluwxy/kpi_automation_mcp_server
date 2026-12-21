from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.core.db import get_db_session
from kpi_mcp.repositories.kpi import KPIRepository
from kpi_mcp.services.kpi import KPIService

SessionDependency = Annotated[AsyncSession, Depends(get_db_session)]


def get_kpi_service(session: SessionDependency) -> KPIService:
    """Dependency to provide an instance of KPIService."""
    return KPIService(KPIRepository(session), session)


KPIServiceDependency = Annotated[KPIService, Depends(get_kpi_service)]
