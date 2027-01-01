import os

# Before the imports that read the settings
os.environ.setdefault("POSTGRES_PASSWORD", "postgres")
os.environ.setdefault("JWT_SECRET_KEY", "test-only-access-token-key-000000000000")
os.environ.setdefault("JWT_REFRESH_SECRET_KEY", "test-only-refresh-token-key-00000000000")

import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy import make_url, text
from sqlalchemy.ext.asyncio import create_async_engine

import db.models  # noqa: F401  registers the tables
from config import config
from db.base import Base, engine
from main import app


@pytest_asyncio.fixture()
async def client() -> AsyncClient:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c


@pytest_asyncio.fixture(scope="session", autouse=True)
async def database():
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
