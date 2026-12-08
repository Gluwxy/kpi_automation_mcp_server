import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, UniqueConstraint, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from kpi_mcp.domain.models.base import (
    Base,
    SoftActiveMixin,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
)

if TYPE_CHECKING:
    from kpi_mcp.domain.models.kpi import KPI
    from kpi_mcp.domain.models.user import User


class Dataset(TimestampMixin, UUIDPrimaryKeyMixin, SoftActiveMixin, Base):
    __tablename__ = "datasets"
    __table_args__ = (
        UniqueConstraint("user_id", "name"),
        UniqueConstraint("user_id", "source_table"),
        {"comment": "Registered data sources per user used to compute KPIs"},
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="RESTRICT")
    )
    name: Mapped[str] = mapped_column(String(50))
    source_table: Mapped[str] = mapped_column(String(63))
    description: Mapped[str | None] = mapped_column(String(500))

    user: Mapped[User] = relationship(back_populates="datasets")
    kpis: Mapped[list[KPI]] = relationship(
        back_populates="dataset", passive_deletes="all"
    )
