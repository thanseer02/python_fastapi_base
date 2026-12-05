# Feature Workflow

Follow these steps when adding a new feature or module:

1. **Model (`app/models/`):** Define SQLAlchemy 2.x ORM entities if persistence is needed.
2. **Migration (`app/database/migrations/`):** Generate and review an Alembic migration.
3. **Repository (`app/repositories/`):** Implement database queries without HTTP or business logic.
4. **Schemas (`app/schemas/`):** Define Pydantic request and response models.
5. **Service (`app/services/`):** Implement business logic and orchestration using repositories.
6. **API Route (`app/api/v1/endpoints/`):** Add thin route handlers, inject dependencies, and register the router in `app/api/v1/router.py`.
7. **Tests (`tests/unit/` & `tests/integration/`):** Add unit tests for the service and integration tests for the API.
8. **Documentation:** Update `README.md` and relevant `docs/*.md` files.
9. **Verify:** Run `ruff`, `mypy`, and `pytest` inside `.venv`.
