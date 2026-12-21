from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession

from kpi_mcp.domain.models.user import User


async def test_commit_in_session_is_not_visible_to_other_connection(
    engine: AsyncEngine,
    db_session: AsyncSession,
) -> None:
    """Verify session.commit() only commits the savepoint, not the outer connection transaction."""
    user = User(
        email="ana.morales@example.com",
        user_name="Ana",
        fullname="Ana Morales",
        password_hash="hashed_secret",
    )
    db_session.add(user)
    await db_session.commit()

    assert await db_session.scalar(select(func.count()).select_from(User)) == 1

    async with engine.connect() as other_connection:
        async with AsyncSession(other_connection) as other_session:
            fetched = await other_session.scalar(
                select(User).where(User.email == "ana.morales@example.com")
            )
            assert fetched is None
