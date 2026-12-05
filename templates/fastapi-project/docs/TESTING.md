# Testing Guide

## Test Structure

- `tests/conftest.py`: Shared fixtures (`test_settings`, `db_session`, `client`).
- `tests/unit/`: Fast, isolated unit tests for services and utilities.
- `tests/integration/`: API endpoint tests using `TestClient` (HTTPX) and overridden test DB sessions.

## Test Database & Dependency Overrides

`tests/conftest.py` creates an isolated in-memory SQLite database per test and overrides `get_db_session` and `get_app_settings` on the FastAPI app.

## Running Tests

Always run tests inside `.venv`:

```bash
python -m pytest
```

Run only unit or integration tests:

```bash
python -m pytest tests/unit
python -m pytest tests/integration
```
