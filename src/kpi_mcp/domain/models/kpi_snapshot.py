import uuid
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    ForeignKey,
    Numeric,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from kpi_mcp.domain.models.base import Base, CreatedAtMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from kpi_mcp.domain.models.kpi import KPI


class KPISnapshot(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "kpi_snapshots"
    __table_args__ = (
        UniqueConstraint("kpi_id", "period_start", "period_end"),
        CheckConstraint("period_end >= period_start", name="period_range"),
        {"comment": "Historical computed values (snapshots) for KPIs"},
    )

    kpi_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("kpis.id", ondelete="RESTRICT")
    )
    value: Mapped[Decimal | None] = mapped_column(Numeric(18, 6))
    period_start: Mapped[date] = mapped_column(Date)
    period_end: Mapped[date] = mapped_column(Date)

    kpi: Mapped[KPI] = relationship(back_populates="snapshots")
