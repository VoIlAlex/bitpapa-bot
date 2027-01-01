import asyncio
import os

# Before the imports that read the settings
os.environ.setdefault("POSTGRES_PASSWORD", "postgres")
os.environ.setdefault("JWT_SECRET_KEY", "test-only-access-token-key-000000000000")
os.environ.setdefault("JWT_REFRESH_SECRET_KEY", "test-only-refresh-token-key-00000000000")

import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy import make_url, text
from sqlalchemy.ext.asyncio import create_async_engine

import db.models  # noqa: F401  registers the tables
from config import config
from db.base import Base, engine
from main import app


@pytest.fixture(scope='session', autouse=True)
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture()
async def client() -> AsyncClient:
    async with AsyncClient(app=app, base_url="http://test") as c:
        yield c


@pytest_asyncio.fixture(scope="session", autouse=True)
async def database(event_loop):
    server = create_async_engine(
        make_url(config.POSTGRES_URL).set(database="postgres"), isolation_level="AUTOCOMMIT"
    )
    async with server.connect() as connection:
        await connection.execute(text(f'DROP DATABASE IF EXISTS "{config.POSTGRES_DB_TEST}"'))
        await connection.execute(text(f'CREATE DATABASE "{config.POSTGRES_DB_TEST}"'))
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()
    async with server.connect() as connection:
        await connection.execute(text(f'DROP DATABASE "{config.POSTGRES_DB_TEST}"'))
    await server.dispose()
