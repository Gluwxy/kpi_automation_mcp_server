from typing import TYPE_CHECKING

from sqlalchemy import Index, String, column, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from kpi_mcp.domain.models.base import (
    Base,
    SoftActiveMixin,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
)

if TYPE_CHECKING:
    from kpi_mcp.domain.models.dataset import Dataset


class User(TimestampMixin, UUIDPrimaryKeyMixin, SoftActiveMixin, Base):
    __tablename__ = "users"
    __table_args__ = (
        Index("ix_users_email_lower", func.lower(column("email")), unique=True),
        Index("ix_users_user_name_lower", func.lower(column("user_name")), unique=True),
        {"comment": "Application users who own datasets and KPIs"},
    )

    user_name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(254))
    password_hash: Mapped[str] = mapped_column(String(255))
    fullname: Mapped[str | None] = mapped_column(String(120))

    datasets: Mapped[list[Dataset]] = relationship(
        back_populates="user", passive_deletes="all"
    )
