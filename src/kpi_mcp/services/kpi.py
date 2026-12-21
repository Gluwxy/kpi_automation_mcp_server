from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.domain.models.kpi import KPI
from kpi_mcp.domain.schemas.kpi import KPICreate
from kpi_mcp.repositories.kpi import KPIRepository


class KPIAlreadyExistsError(Exception):
    """Raised when a KPI already exists in the system."""


class KPIService:
    """Service layer for managing KPI operations."""

    def __init__(self, repository: KPIRepository, session: AsyncSession) -> None:
        self.repository = repository
        self.session = session

    async def create(self, data: KPICreate) -> KPI:
        """Create a new KPI if it doesn't already exist."""
        if await self.repository.get_by_name(data.name):
            raise KPIAlreadyExistsError(f"KPI with name '{data.name}' already exists.")
        kpi = await self.repository.add(KPI(**data.model_dump()))
        await self.session.commit()
        return kpi
