import uuid
from datetime import datetime
from typing import ClassVar

from sqlalchemy import DateTime, MetaData, Uuid, func, true
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    """Base Class for ORM Models (SQLAlchemy)"""

    metadata: ClassVar[MetaData] = MetaData(
        schema="kpi_mcp", naming_convention=NAMING_CONVENTION
    )


class UUIDPrimaryKeyMixin:
    """Adds a UUID primary key column (`id`) generated via UUIDv7."""

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid7, sort_order=-10
    )


class CreatedAtMixin:
    """Adds a timezone-aware `created_at` timestamp set on insert."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), sort_order=20
    )


class UpdatedAtMixin:
    """Adds a timezone-aware `updated_at` timestamp updated on ORM updates."""

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        sort_order=30,
    )


class SoftActiveMixin:
    """Adds an `is_active` boolean flag to toggle active status without deleting rows."""

    is_active: Mapped[bool] = mapped_column(server_default=true(), sort_order=10)


class TimestampMixin(CreatedAtMixin, UpdatedAtMixin):
    """Adds both `created_at` and `updated_at` UTC-aware timestamp columns."""


# from sqlalchemy.orm import configure_mappers
# import kpi_mcp.domain.models  # noqa: F401 - asegura que todos los modelos estén registrados
# from kpi_mcp.domain.models.base import Base

# configure_mappers()

# for table in Base.metadata.sorted_tables:
#   for fk in table.foreign_keys:
#     print(
#         f"{fk.parent.table.fullname}.{fk.parent.name} "
#         f"-> {fk.column.table.fullname}.{fk.column.name} "
#         f"(raw={fk.target_fullname})"
#     )
