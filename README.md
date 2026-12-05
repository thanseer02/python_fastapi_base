# FastAPI Base

A reusable, production-ready FastAPI modular monolith starter project with clean architecture, SQLAlchemy 2.x, Alembic, pydantic-settings, Ruff, mypy, and pytest.

## Features

- Modular monolith structure with strict separation of concerns
- Versioned API routing (`/api/v1`) with OpenAPI documentation
- Centralized configuration via `pydantic-settings` and `.env`
- SQLAlchemy 2.x session management and Alembic migrations
- Centralized exception handling, structured logging, and security foundations
- Unit and integration test setup with `pytest` and `TestClient`
- Ruff linting/formatting, mypy type checking, Docker, and GitHub Actions CI

## Prerequisites

- Python 3.11+
- PostgreSQL (optional for local quickstart; SQLite is configured by default in `.env.example`)

## Virtual Environment Setup

Create `.venv` in the project root:

```bash
python3 -m venv .venv
```

Activate `.venv`:

- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```
- **Windows PowerShell:**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **Windows CMD:**
  ```cmd
  .venv\Scripts\activate.bat
  ```

Verify the active interpreter points to `.venv`:

```bash
python -c "import sys; print(sys.executable)"
```

## Installation

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Configuration

Copy `.env.example` to `.env` and adjust values as needed:

```bash
cp .env.example .env
```

## Run Commands

Start the development server inside `.venv`:

```bash
python -m uvicorn app.main:app --reload
```

## Test & Lint Commands

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy app
```

## Database Migrations

```bash
python -m alembic upgrade head
```

## API Documentation URLs

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`
- Health Check: `http://localhost:8000/api/v1/health`
- Readiness Check: `http://localhost:8000/api/v1/health/ready`
# python_fastapi_base
