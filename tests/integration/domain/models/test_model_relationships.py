from datetime import date
from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.domain.models.dataset import Dataset
from kpi_mcp.domain.models.kpi import KPI, ScheduleFrequency
from kpi_mcp.domain.models.kpi_snapshot import KPISnapshot
from kpi_mcp.domain.models.user import User


async def test_full_hierarchy_user_dataset_kpi_snapshot(
    db_session: AsyncSession,
) -> None:
    """Verify creating User -> Dataset -> KPI -> KPISnapshot and foreign key wiring."""
    user = User(
        email="carlos@example.com",
        user_name="carlos_q",
        fullname="Carlos Quiroz",
        password_hash="hashed_secret",
    )
    dataset = Dataset(
        user=user,
        name="sales_2026",
        source_table="public.fact_sales",
        description="Ventas mensuales",
    )
    kpi = KPI(
        dataset=dataset,
        name="monthly_revenue",
        description="Ingreso total del periodo",
        schedule_frequency=ScheduleFrequency.MONTHLY,
        kpi_expression={"agg": "sum", "field": "amount"},
        unit_format="USD",
    )
    snapshot = KPISnapshot(
        kpi=kpi,
        value=Decimal("12540.500000"),
        period_start=date(2026, 1, 1),
        period_end=date(2026, 1, 31),
    )

    db_session.add(snapshot)
    await db_session.commit()

    assert user.id is not None
    assert dataset.id is not None
    assert kpi.id is not None
    assert snapshot.id is not None
    assert dataset.user_id == user.id
    assert kpi.dataset_id == dataset.id
    assert snapshot.kpi_id == kpi.id
