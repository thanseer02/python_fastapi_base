"""Shared API dependencies."""

from collections.abc import Generator

from app.core.config import Settings, get_settings
from app.database.session import get_db
from sqlalchemy.orm import Session


def get_app_settings() -> Settings:
    """Provide application settings as a FastAPI dependency."""
    return get_settings()


def get_db_session() -> Generator[Session, None, None]:
    """Provide a database session as a FastAPI dependency."""
    yield from get_db()
