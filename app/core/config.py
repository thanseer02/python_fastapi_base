"""Application configuration loaded via pydantic-settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Centralized application settings validated at startup."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = Field(default="fastapi-base")
    app_version: str = Field(default="0.1.0")
    environment: Literal["development", "testing", "production"] = Field(default="development")
    debug: bool = Field(default=False)
    log_level: str = Field(default="INFO")

    api_v1_prefix: str = Field(default="/api/v1")
    cors_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:3000", "http://localhost:8000"]
    )

    secret_key: str = Field(default="change-me-in-production-use-a-long-random-string")
    database_url: str = Field(default="sqlite:///./app.db")


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings instance."""
    return Settings()
