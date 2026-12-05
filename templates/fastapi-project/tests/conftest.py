"""Shared pytest fixtures for unit and integration tests."""

from collections.abc import Generator

import pytest
from app.api.dependencies import get_app_settings, get_db_session
from app.core.config import Settings
from app.database.base import Base
from app.main import create_app
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool


@pytest.fixture
def test_settings() -> Settings:
    """Return isolated test settings."""
    return Settings(
        app_name="fastapi-base-test",
        app_version="0.1.0",
        environment="testing",
        debug=True,
        database_url="sqlite://",
    )


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    """Provide an isolated in-memory SQLite session for tests."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    testing_session_local = sessionmaker(
        bind=engine, autocommit=False, autoflush=False, expire_on_commit=False
    )
    session = testing_session_local()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(test_settings: Settings, db_session: Session) -> Generator[TestClient, None, None]:
    """Provide a FastAPI TestClient with overridden settings and DB session."""
    app = create_app(settings=test_settings)
    app.dependency_overrides[get_app_settings] = lambda: test_settings

    def _override_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db_session] = _override_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
