"""Health repository for database connectivity checks."""

from sqlalchemy import text
from sqlalchemy.orm import Session


class HealthRepository:
    """Encapsulates database health verification queries."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def ping(self) -> bool:
        """Execute a lightweight query to verify database connectivity."""
        self._db.execute(text("SELECT 1"))
        return True
