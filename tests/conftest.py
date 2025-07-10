from collections.abc import AsyncGenerator
import pytest
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from config import app_settings


@pytest.fixture(scope='function')
async def db_session_for_test() -> AsyncGenerator[AsyncSession, None]:
    engine = create_async_engine(app_settings.async_db_uri, echo=True)
    TestingSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

    async with engine.connect() as connection:
        transaction = await connection.begin()

        session = TestingSessionLocal(bind=connection)

        yield session

        await session.close()
        await transaction.rollback()

    await engine.dispose()
