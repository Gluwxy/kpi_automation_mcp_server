from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.domain.models.dataset import Dataset
from kpi_mcp.domain.models.kpi import KPI
from kpi_mcp.domain.models.kpi_snapshot import KPISnapshot
from kpi_mcp.domain.models.user import User


async def test_kpi_snapshot_check_constraint_period_range(
    db_session: AsyncSession,
) -> None:
    """Verify period_end earlier than period_start fails the check constraint."""

    user = User(
        email="val@example.com",
        user_name="val_user",
        fullname="Valeria",
        password_hash="hash",
    )
    dataset = Dataset(
        user=user,
        name="orders",
        source_table="public.orders",
    )
    kpi = KPI(
        dataset=dataset,
        name="order_count",
        kpi_expression={"agg": "count", "field": "id"},
    )
    invalid_snapshot = KPISnapshot(
        kpi=kpi,
        value=Decimal("10.000000"),
        period_start=date(2026, 2, 15),
        period_end=date(2026, 2, 1),
    )

    db_session.add(invalid_snapshot)
    with pytest.raises(IntegrityError):
        await db_session.commit()
