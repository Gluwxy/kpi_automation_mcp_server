import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from kpi_mcp.domain.models.user import User

# def _extract_pg_error_details(exc: IntegrityError) -> tuple[str | None, str | None]:
#     """Extract the PostgreSQL error details from an IntegrityError."""
#     orig = exc.orig
#     if orig is None:
#         return None, None

#     diag = getattr(orig, "diag", None)
#     sqlstate = getattr(orig, "sqlstate", None) or getattr(diag, "sqlstate", None)
#     constraint_name = getattr(diag, "constraint_name", None) if diag is not None else None

#     return sqlstate, constraint_name


async def test_unique_case_sensitive_user_name_constraint(db_session: AsyncSession) -> None:
    """Verify that inserting two users with the same user_name (case-insensitive) raises an IntegrityError."""
    user1 = User(
        email="ana.morales@example.com",
        user_name="Ana",
        fullname="Ana Morales",
        password_hash="hashed_secret",
    )
    db_session.add(user1)
    await db_session.commit()

    user2 = User(
        email="ana.morales2@example.com",
        user_name="ana",
        fullname="Ana Morales2",
        password_hash="hashed_secret2",
    )
    db_session.add(user2)
    with pytest.raises(IntegrityError) as exc_info:
        await db_session.commit()
        assert exc_info.value.orig.pgcode == "23505"  # Unique violation error code


async def test_unique_email_constraint(db_session: AsyncSession) -> None:
    """Verify that inserting two users with the same email raises an IntegrityError."""
    user1 = User(
        email="ana.morales@example.com",
        user_name="Ana",
        fullname="Ana Morales",
        password_hash="hashed_secret",
    )
    db_session.add(user1)
    await db_session.commit()

    user2 = User(
        email="ana.morales@example.com",
        user_name="Ana2",
        fullname="Ana Morales2",
        password_hash="hashed_secret2",
    )
    db_session.add(user2)
    with pytest.raises(IntegrityError):
        await db_session.commit()


async def test_insert_and_query_user_with_commit(db_session: AsyncSession) -> None:
    """Verify inserting a user and committing makes it queryable within the savepoint."""
    user = User(
        email="ana.morales@example.com",
        user_name="Ana",
        fullname="Ana Morales",
        password_hash="hashed_secret",
    )
    db_session.add(user)
    await db_session.commit()

    fetched = await db_session.scalar(
        select(User).where(User.email == "ana.morales@example.com")
    )
    assert fetched is not None
    assert fetched.id is not None
    assert fetched.user_name == "Ana"
    assert fetched.email == "ana.morales@example.com"
    assert fetched.fullname == "Ana Morales"
    assert fetched.password_hash == "hashed_secret"
    assert fetched.is_active is True


from sqlalchemy import func
from sqlalchemy.ext.asyncio import AsyncEngine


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
