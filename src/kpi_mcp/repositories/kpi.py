from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.domain.models.kpi import KPI


class KPIRepository:
    """Repository for managing KPI entities."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_name(self, name: str) -> KPI | None:
        """Retrieve a KPI by its name."""

        stmt = select(KPI).where(KPI.name == name)
        return await self.session.scalar(stmt)

    async def add(self, kpi: KPI) -> KPI:
        """Add a new KPI to the repository."""

        self.session.add(kpi)
        await self.session.flush()
        return kpi
