"""Health and readiness endpoints."""

from app.api.dependencies import get_app_settings, get_db_session
from app.core.config import Settings
from app.schemas.health import HealthResponse, ReadinessResponse
from app.services.health import HealthService
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Liveness check",
)
def health_check(
    settings: Settings = Depends(get_app_settings),
) -> HealthResponse:
    """Return basic application liveness status."""
    service = HealthService(settings=settings)
    return service.get_health()


@router.get(
    "/ready",
    response_model=ReadinessResponse,
    status_code=status.HTTP_200_OK,
    summary="Readiness check",
)
def readiness_check(
    db: Session = Depends(get_db_session),
    settings: Settings = Depends(get_app_settings),
) -> ReadinessResponse:
    """Verify application readiness including database connectivity."""
    service = HealthService(settings=settings, db=db)
    return service.get_readiness()
