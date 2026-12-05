"""Unit tests for HealthService."""

from app.core.config import Settings
from app.services.health import HealthService


def test_get_health_returns_ok(test_settings: Settings) -> None:
    service = HealthService(settings=test_settings)
    result = service.get_health()

    assert result.status == "ok"
    assert result.app_name == "fastapi-base-test"
    assert result.environment == "testing"
