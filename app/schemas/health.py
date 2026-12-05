"""Health and readiness response schemas."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Liveness check response."""

    status: str
    app_name: str
    version: str
    environment: str


class ReadinessResponse(BaseModel):
    """Readiness check response including database status."""

    status: str
    database: str
