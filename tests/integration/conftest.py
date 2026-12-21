from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
)
from sqlalchemy.schema import CreateSchema, DropSchema

import kpi_mcp.domain.models  # noqa: F401
from kpi_mcp.core import db as db_module
from kpi_mcp.domain.models.base import Base
from kpi_mcp.domain.models.dataset import Dataset
from kpi_mcp.domain.models.user import User


def _assert_test_db(engine: AsyncEngine) -> None:
    db_name = engine.url.database
    assert db_name and db_name.endswith("_test"), (
        f"Refusing to run destructive test setup on non-test database: {db_name!r}"
    )


@pytest_asyncio.fixture(scope="session")
async def engine() -> AsyncGenerator[AsyncEngine]:
    mp = pytest.MonkeyPatch()

    mp.setenv("POSTGRES_DB", "kpi_mcp_test")

    await db_module.dispose_async_engine()

    test_engine: AsyncEngine = db_module.get_async_engine()
    _assert_test_db(test_engine)

    schema = Base.metadata.schema

    assert schema, "Base.metadata.schema must be set for tests"

    async with test_engine.begin() as conn:
        await conn.execute(CreateSchema(schema, if_not_exists=True))
        await conn.run_sync(Base.metadata.create_all)

    try:
        yield test_engine
    finally:
        _assert_test_db(test_engine)
        async with test_engine.begin() as conn:
            await conn.execute(DropSchema(schema, cascade=True, if_exists=True))
        await db_module.dispose_async_engine()
        mp.undo()


@pytest_asyncio.fixture
async def db_session(
    session_factory: async_sessionmaker[AsyncSession],
) -> AsyncGenerator[AsyncSession]:
    async with session_factory() as session:
        yield session


@pytest_asyncio.fixture
async def session_factory(
    engine: AsyncEngine,
) -> AsyncGenerator[async_sessionmaker[AsyncSession]]:
    async with engine.connect() as connection:
        transaction = await connection.begin()
        factory = async_sessionmaker(
            bind=connection,
            expire_on_commit=False,
            autoflush=False,
            join_transaction_mode="create_savepoint",
        )
        try:
            yield factory
        finally:
            if transaction.is_active:
                await transaction.rollback()


@pytest_asyncio.fixture
async def user(db_session: AsyncSession) -> User:
    user = User(
        email="ana.morales@example.com",
        user_name="Ana",
        fullname="Ana Morales",
        password_hash="hashed_secret",
    )
    db_session.add(user)
    return user


@pytest_asyncio.fixture
async def dataset(db_session: AsyncSession, user: User) -> Dataset:
    dataset = Dataset(
        user=user,
        name="siap_gto_mun_2003",
        source_table="siap_cultivos_anual",
        description="Agricultural production dataset",
    )

    db_session.add(dataset)
    await db_session.flush()

    return dataset
