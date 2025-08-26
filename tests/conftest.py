import pytest
import pytest_asyncio
import asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool
from app.db.database import Base, get_db
from app.main import app
from app.db.models import Wallet
import uuid

TEST_DATABASE_URL = (
    "postgresql+asyncpg://test_user:test_password@localhost:5432/test_db"
)


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


engine_test = create_async_engine(TEST_DATABASE_URL, future=True, poolclass=NullPool)

TestingSessionLocal = async_sessionmaker(
    bind=engine_test, expire_on_commit=False, class_=AsyncSession
)


@pytest_asyncio.fixture(scope="function", autouse=True)
async def prepare_database():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture(scope="function")
async def wallet():
    async with TestingSessionLocal() as session:
        wallet_id = uuid.uuid4()
        wallet = Wallet(id=wallet_id, balance=1000)
        session.add(wallet)
        await session.commit()
        await session.refresh(wallet)
        return wallet


@pytest_asyncio.fixture(scope="function")
async def async_client():
    async def override_get_db():
        async with TestingSessionLocal() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    client = AsyncClient(transport=ASGITransport(app=app), base_url="http://test")
    yield client
    await client.aclose()
    app.dependency_overrides.clear()
