import os
from asgi_lifespan import LifespanManager
from httpx2 import ASGITransport, AsyncClient
import pytest
from testcontainers.community.postgres import PostgresContainer

_postgres = PostgresContainer("postgres:17", driver="asyncpg")
_postgres.start()

os.environ["DATABASE_URL"] = _postgres.get_connection_url()

def pytest_sessionfinish(session, exitstatus):
    _postgres.stop()

@pytest.fixture
async def client():
    from app.db import Base, engine
    from app.main import app

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.drop_all)

    async with LifespanManager(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            yield client