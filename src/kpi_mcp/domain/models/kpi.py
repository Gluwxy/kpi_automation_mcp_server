import uuid
from enum import StrEnum
from typing import TYPE_CHECKING, Any

from sqlalchemy import (
    Enum as SQLEnum,
)
from sqlalchemy import (
    ForeignKey,
    String,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from kpi_mcp.domain.models.base import (
    Base,
    SoftActiveMixin,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
)

if TYPE_CHECKING:
    from kpi_mcp.domain.models.dataset import Dataset
    from kpi_mcp.domain.models.kpi_snapshot import KPISnapshot


class ScheduleFrequency(StrEnum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    ANNUAL = "annual"


class KPI(TimestampMixin, UUIDPrimaryKeyMixin, SoftActiveMixin, Base):
    __tablename__ = "kpis"
    __table_args__ = (
        UniqueConstraint("dataset_id", "name"),
        {"comment": "KPI definitions tailored per dataset"},
    )

    name: Mapped[str] = mapped_column(String(50), nullable=False)
    dataset_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("datasets.id", ondelete="RESTRICT"), nullable=False
    )
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    schedule_frequency: Mapped[ScheduleFrequency | None] = mapped_column(
        SQLEnum(
            ScheduleFrequency,
            name="schedule_frequency",
            length=20,
            native_enum=False,
            create_constraint=True,
            values_callable=lambda enum_cls: [item.value for item in enum_cls],
        ),
        nullable=True,
    )
    kpi_expression: Mapped[dict[str, Any]] = mapped_column(
        JSONB,
        nullable=False,
        comment="Structured JSON definition of the KPI aggregation or formula",
    )
    unit_format: Mapped[str | None] = mapped_column(String(20), nullable=True)

    dataset: Mapped[Dataset] = relationship(back_populates="kpis")
    snapshots: Mapped[list[KPISnapshot]] = relationship(
        back_populates="kpi", passive_deletes="all"
    )
