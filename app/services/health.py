"""Health and readiness business logic."""

from app.core.config import Settings
from app.core.exceptions import AppError
from app.core.logging import get_logger
from app.repositories.health import HealthRepository
from app.schemas.health import HealthResponse, ReadinessResponse
from fastapi import status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

logger = get_logger(__name__)


class HealthService:
    """Coordinates health and readiness checks."""

    def __init__(self, settings: Settings, db: Session | None = None) -> None:
        self._settings = settings
        self._db = db

    def get_health(self) -> HealthResponse:
        """Return application liveness metadata."""
        return HealthResponse(
            status="ok",
            app_name=self._settings.app_name,
            version=self._settings.app_version,
            environment=self._settings.environment,
        )

    def get_readiness(self) -> ReadinessResponse:
        """Verify database connectivity via HealthRepository."""
        if self._db is None:
            raise AppError(
                message="Database session is not available.",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                code="database_unavailable",
            )
        repo = HealthRepository(self._db)
        try:
            repo.ping()
        except SQLAlchemyError as exc:
            logger.error("Database readiness check failed: %s", exc)
            raise AppError(
                message="Database is unavailable.",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                code="database_unavailable",
            ) from exc

        return ReadinessResponse(status="ready", database="connected")
