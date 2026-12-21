import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from tests.factories import make_user

from kpi_mcp.core.db_errors import PG_UNIQUE_VIOLATION, extract_pg_error_details
from kpi_mcp.domain.models.user import User


async def test_user_round_trips_through_database(db_session: AsyncSession) -> None:
    """A saved user is read back from the database with the same values and defaults."""

    user = make_user(fullname="Ana Morales")  # Default user
    db_session.add(user)
    await db_session.flush()
    user_id = user.id
    db_session.expunge_all()

    fetched = await db_session.scalar(select(User).where(User.id == user_id))

    assert fetched is not None
    assert fetched is not user
    assert fetched.id is not None
    assert fetched.created_at is not None
    assert fetched.updated_at is not None
    assert fetched.user_name == "Ana"
    assert fetched.email == "ana.morales@example.com"
    assert fetched.fullname == "Ana Morales"
    assert fetched.password_hash == "hashed_secret"
    assert fetched.is_active is True


async def test_none_fullname_round_trips(db_session: AsyncSession) -> None:
    """A user can be persisted with a Null fullname."""

    user = make_user(fullname=None)
    db_session.add(user)
    await db_session.flush()
    user_id = user.id
    db_session.expunge_all()

    fetched = await db_session.scalar(select(User).where(User.id == user_id))
    assert fetched is not None
    assert fetched.fullname is None


async def test_session_remains_usable_after_failed_flush_and_rollback(
    db_session: AsyncSession,
) -> None:
    """Rolling back a failed savepoint keeps the session usable and leaves prior flushed state"""

    first_user = make_user(
        email="ana.morales@example.com", fullname="Ana Morales"
    )  # Default user
    second_user = make_user(
        user_name="Carlos",
        email="carlos.torres@example.com",
        password_hash="hashed_secret2",
        fullname="Carlos Torres",
    )
    db_session.add_all([first_user, second_user])
    await db_session.flush()

    with pytest.raises(IntegrityError):
        async with db_session.begin_nested():
            second_user.email = "ana.morales@example.com"
            await db_session.flush()

    third_user = make_user(
        user_name="Sofia",
        email="sofia.lopez@example.com",
        password_hash="hashed_secret3",
        fullname="Sofia Lopez",
    )
    db_session.add(third_user)
    await db_session.flush()

    usernames = (await db_session.scalars(select(User.user_name))).all()
    assert set(usernames) == {"Ana", "Carlos", "Sofia"}


async def test_unique_case_insensitive_user_name_constraint(
    db_session: AsyncSession,
) -> None:
    """Two users whose user_name differs only in case violate the unique index."""

    db_session.add(make_user(user_name="Ana"))  # Default user
    await db_session.flush()

    db_session.add(
        make_user(
            user_name="ana",
            email="ana.morales2@example.com",
            password_hash="hashed_secret2",
            fullname="Ana Morales",
        )
    )
    with pytest.raises(IntegrityError) as exc_info:
        await db_session.flush()
    await db_session.rollback()

    sqlstate, constraint = extract_pg_error_details(exc_info.value)
    assert sqlstate == PG_UNIQUE_VIOLATION
    assert constraint == "ix_users_user_name_lower"


async def test_unique_case_insensitive_email_constraint(
    db_session: AsyncSession,
) -> None:
    """Two users whose email differs only in case violate the unique index."""

    db_session.add(make_user(email="ana.morales@example.com"))
    await db_session.flush()

    db_session.add(
        make_user(
            user_name="Ana2",
            email="Ana.morales@example.com",
            password_hash="hashed_secret2",
            fullname="Ana Morales",
        )
    )

    with pytest.raises(IntegrityError) as exc_info:
        await db_session.flush()
    await db_session.rollback()

    sqlstate, constraint = extract_pg_error_details(exc_info.value)
    assert sqlstate == PG_UNIQUE_VIOLATION
    assert constraint == "ix_users_email_lower"
