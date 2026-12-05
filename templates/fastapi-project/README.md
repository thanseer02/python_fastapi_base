# FastAPI Base

A reusable, scalable, maintainable, secure, and production-ready FastAPI starter project built with a **modular monolith** architecture. This repository is a generic foundation for future backend services—it intentionally contains no domain-specific business features.

---

## 1. Project Overview

- **Purpose:** Provide a clean, production-grade FastAPI starting point with strict separation of concerns, dependency injection, database migrations, structured logging, centralized error handling, and automated testing.
- **Main Features:**
  - Modular monolith layout (`api`, `schemas`, `services`, `repositories`, `models`, `core`, `modules`)
  - Versioned API routing (`/api/v1`) with OpenAPI / Swagger UI / ReDoc
  - Environment-validated configuration via `pydantic-settings`
  - SQLAlchemy 2.x session management and Alembic migrations
  - Centralized exception handling, structured logging, and PBKDF2-HMAC-SHA256 security helpers
  - Unit and integration tests with `pytest` and `TestClient` (HTTPX)
  - Ruff linting/formatting, mypy type checking, Docker, Docker Compose, and GitHub Actions CI
- **Architecture Approach:** Clean, layered modular monolith where HTTP transport, validation, business logic, and database persistence are strictly separated.
- **Technology Stack:** Python, FastAPI, Uvicorn, Pydantic v2, pydantic-settings, SQLAlchemy 2.x, Alembic, PostgreSQL (`psycopg`), pytest, HTTPX, Ruff, mypy.

---

## 2. Technology and Version Information

### Verified Versions (from `pyproject.toml` and `.venv`)

| Component | `pyproject.toml` Constraint | Verified `.venv` Version |
| :--- | :--- | :--- |
| Python | `>=3.11` | `3.15.2` |
| FastAPI | `>=0.115.0,<1.0.0` | `0.165.1` |
| Uvicorn (`uvicorn[standard]`) | `>=0.32.0,<1.0.0` | `0.55.0` |
| Pydantic | `>=2.9.0,<3.0.0` | `2.14.4` |
| pydantic-settings | `>=2.6.0,<3.0.0` | `2.16.4` |
| SQLAlchemy | `>=2.0.35,<3.0.0` | `2.1.10` |
| Alembic | `>=1.14.0,<2.0.0` | `1.20.1` |
| PostgreSQL Driver (`psycopg[binary]`) | `>=3.2.0,<4.0.0` | `3.3.9` |
| pytest | `>=8.3.0,<9.0.0` | `8.4.2` |
| HTTPX | `>=0.27.0,<1.0.0` | `0.29.0` |
| Ruff | `>=0.8.0,<1.0.0` | `0.17.6` |
| mypy | `>=1.13.0,<2.0.0` | `1.20.2` |

### Python Version & Dependency Management

- **Required Python Version:** `>=3.11` (configured in `pyproject.toml`). Python 3.11+ provides modern typing ergonomics (`X | Y`, `Self`), performance improvements, and full compatibility with FastAPI, Pydantic v2, and SQLAlchemy 2.x.
- **Where Versions Are Defined:** All runtime and development dependencies are declared in `pyproject.toml`.
- **How to Check Versions & Interpreter:**
  ```bash
  python --version
  python -c "import sys; print(sys.executable)"
  python -m pip --version
  python -m pip list
  ```
- **Updating Dependencies Safely:** Update constraints in `pyproject.toml`, run `python -m pip install -e ".[dev]"` inside `.venv`, and run `python -m ruff check .`, `python -m mypy app`, and `python -m pytest` to verify compatibility.

---

## 3. Prerequisites

- **Python 3.11+**
  - macOS: `brew install python@3.12`
  - Linux (Ubuntu/Debian): `sudo apt update && sudo apt install python3 python3-venv python3-pip`
  - Windows: Install from [python.org](https://www.python.org/downloads/) (check **Add Python to PATH**).
  - Verify: `python3 --version` (macOS/Linux) or `py --version` (Windows).
- **Git:** `git --version`
- **PostgreSQL (optional for local quickstart; SQLite is default in `.env.example`):** `psql --version`
- **Docker (optional for containerized runs):** `docker --version` and `docker compose version`

---

## 4. Virtual Environment Setup

A Python virtual environment (`.venv`) isolates project dependencies from the global Python installation, preventing version conflicts across projects. **Never install project dependencies globally or use `sudo pip`.**

### Create `.venv`

- **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  ```
- **Windows:**
  ```powershell
  py -m venv .venv
  ```

### Activate `.venv`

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

### Confirm Activation

```bash
python -c "import sys; print(sys.executable)"
```
The output **must** point to `<project-root>/.venv/bin/python` (macOS/Linux) or `<project-root>\.venv\Scripts\python.exe` (Windows).

### Deactivate or Recreate

- **Deactivate:**
  ```bash
  deactivate
  ```
- **Recreate if corrupted:**
  ```bash
  rm -rf .venv
  python3 -m venv .venv
  ```

---

## 5. Dependency Installation

All commands below must run inside the active `.venv`.

1. **Upgrade `pip`:**
   ```bash
   python -m pip install --upgrade pip
   ```
2. **Install runtime dependencies only (production):**
   ```bash
   python -m pip install -e .
   ```
3. **Install runtime + development dependencies (`pytest`, `httpx`, `ruff`, `mypy`):**
   ```bash
   python -m pip install -e ".[dev]"
   ```

- **Runtime vs. Development Dependencies:** Runtime dependencies (`dependencies` in `pyproject.toml`) are required to run the FastAPI application. Development dependencies (`[project.optional-dependencies].dev`) are used for testing, linting, formatting, and static type checking.
- **Adding/Removing Packages:** Edit `pyproject.toml` and re-run `python -m pip install -e ".[dev]"`.

---

## 6. Project Folder Structure

```text
fastapi-base/
├── app/
│   ├── main.py                  # FastAPI app factory, middleware, router registration
│   ├── api/
│   │   ├── dependencies.py      # Shared FastAPI dependencies (settings, DB session)
│   │   └── v1/
│   │       ├── router.py        # Aggregates all v1 endpoint routers
│   │       └── endpoints/
│   │           └── health.py    # Liveness (/health) and readiness (/health/ready)
│   ├── core/
│   │   ├── config.py            # pydantic-settings configuration
│   │   ├── exceptions.py        # AppError & global exception handlers
│   │   ├── logging.py           # Structured logging setup
│   │   └── security.py          # Password hashing & token generation helpers
│   ├── database/
│   │   ├── base.py              # SQLAlchemy 2.x DeclarativeBase
│   │   ├── session.py           # Engine, SessionLocal, get_db()
│   │   └── migrations/          # Alembic migration environment & versions
│   ├── models/                  # SQLAlchemy ORM models
│   ├── schemas/                 # Pydantic v2 request/response schemas
│   ├── repositories/            # Data access / persistence classes
│   ├── services/                # Business logic & orchestration
│   ├── dependencies/            # Reusable dependency providers
│   ├── integrations/            # External APIs & third-party clients
│   ├── modules/                 # Self-contained future domain modules
│   └── utils/                   # Pure, stateless utility helpers
├── tests/
│   ├── conftest.py              # Shared fixtures (test_settings, db_session, client)
│   ├── unit/                    # Isolated unit tests
│   └── integration/             # API integration tests via TestClient
├── scripts/                     # Maintenance and utility scripts
├── docs/                        # Detailed architecture, standards, and ADRs
├── .github/workflows/ci.yml     # CI pipeline (Ruff, mypy, pytest)
├── .env.example                 # Safe placeholder environment variables
├── .gitignore                   # Excludes .venv, .env, caches, DB files
├── alembic.ini                  # Alembic configuration
├── Dockerfile                   # Production container image
├── docker-compose.yml           # Local API + PostgreSQL services
├── pyproject.toml               # Project metadata, dependencies, tool configs
├── README.md                    # Primary project manual
└── MASTER_PROMPT.md             # AI & engineering rules
```

---

## 7. Application Execution

- **Development (with auto-reload):**
  ```bash
  python -m uvicorn app.main:app --reload
  ```
- **Production:**
  ```bash
  python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
  ```
  - `app.main:app`: Imports the `app` FastAPI instance from `app/main.py`.
  - `--reload`: Watches for file changes (development only).
  - `--host 0.0.0.0 --port 8000`: Binds to all interfaces on port 8000.

- **Default URLs:**
  - Base URL: `http://127.0.0.1:8000`
  - Swagger UI: `http://127.0.0.1:8000/docs`
  - ReDoc: `http://127.0.0.1:8000/redoc`
  - OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`
  - Health: `http://127.0.0.1:8000/api/v1/health`
  - Readiness: `http://127.0.0.1:8000/api/v1/health/ready`
- **Stopping & Port Conflicts:** Press `Ctrl+C` to stop Uvicorn. If port `8000` is in use, pass `--port 8001` or stop the conflicting process.

---

## 8. Application Request Lifecycle

```text
Client
  -> API Router (app/api/v1/endpoints/)
  -> Request Schema (app/schemas/)
  -> Dependency Injection (app/api/dependencies.py)
  -> Service (app/services/)
  -> Repository (app/repositories/)
  -> Database (app/database/)
  -> Response Schema (app/schemas/)
  -> Client
```

- **API Router:** Matches the HTTP route, delegates to the service, and returns the serialized response. Contains **no** business logic or DB queries.
- **Request/Response Schema:** Validates incoming payloads and shapes outgoing JSON. Never used as ORM models.
- **Dependency Injection:** Provides `Settings` and `Session` to endpoints.
- **Service:** Executes business rules and coordinates repositories. Never depends on HTTP request objects.
- **Repository:** Executes SQLAlchemy queries and returns domain data. Never returns HTTP responses.

---

## 9. Environment Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Example `.env` (safe placeholders):
   ```dotenv
   APP_NAME=fastapi-base
   APP_VERSION=0.1.0
   ENVIRONMENT=development
   DEBUG=true
   LOG_LEVEL=INFO

   API_V1_PREFIX=/api/v1
   CORS_ORIGINS=["http://localhost:3000","http://localhost:8000"]

   SECRET_KEY=change-me-in-production-use-a-long-random-string
   DATABASE_URL=sqlite:///./app.db
   ```
3. Configuration is loaded and validated at startup by `Settings` in `app/core/config.py` using `pydantic-settings`. Use `ENVIRONMENT=development|testing|production` to switch behavior safely.

---

## 10. Database Setup

- **Technology & Driver:** SQLAlchemy 2.x with `psycopg[binary]` for PostgreSQL (and SQLite supported for local quickstart).
- **Sessions & Models:** `app/database/session.py` manages `engine`, `SessionLocal`, and `get_db()`. All ORM models inherit from `Base` in `app/database/base.py`.
- **Repositories:** Database queries live in `app/repositories/` (see `app/repositories/health.py`).
- **Alembic Migrations (run inside `.venv`):**
  ```bash
  python -m alembic revision --autogenerate -m "description"
  python -m alembic upgrade head
  python -m alembic downgrade -1
  python -m alembic current
  python -m alembic history
  ```

---

## 11. Testing

- **Unit Tests (`tests/unit/`):** Test services and core utilities in isolation.
- **Integration Tests (`tests/integration/`):** Test HTTP endpoints via `TestClient` with `app.dependency_overrides` for `get_db_session` and `get_app_settings` (configured in `tests/conftest.py` using an in-memory SQLite database).
- **Commands (inside `.venv`):**
  ```bash
  python -m pytest
  python -m pytest tests/unit
  python -m pytest tests/integration
  python -m pytest -v
  ```
  *(To use `--cov=app`, install `pytest-cov` in dev dependencies.)*
- **Adding a Test:** Create a `test_*.py` file under `tests/unit/` or `tests/integration/` and use the `test_settings`, `db_session`, or `client` fixtures from `tests/conftest.py`.

---

## 12. Code Quality

Run inside `.venv`:

```bash
python -m ruff check .
python -m ruff format .
python -m mypy app
```

- **Conventions:** PEP 8, `snake_case` for functions/modules, `PascalCase` for classes/schemas, explicit type hints on all functions, docstrings on public classes/functions, and `AppError` + `get_logger(__name__)` for errors and logging (never `print()`).

---

## 13. Adding a New Feature

Follow this sequence for any new generic module:
1. Create a module directory under `app/modules/<name>/` (or place files in the standard layers).
2. Add the SQLAlchemy ORM model in `app/models/`.
3. Create Pydantic request/response schemas in `app/schemas/`.
4. Implement persistence methods in `app/repositories/`.
5. Implement business logic in `app/services/`.
6. Add thin route handlers in `app/api/v1/endpoints/`.
7. Register the router in `app/api/v1/router.py`.
8. Add unit and integration tests in `tests/unit/` and `tests/integration/`.
9. Generate and apply Alembic migrations if models changed.
10. Update `README.md` and `docs/*.md`.

---

## 14. Docker and Production

- **Local vs. Docker:** Local development uses `.venv` directly without Docker. Docker Compose is available for containerized testing with PostgreSQL:
  ```bash
  cp .env.example .env
  docker compose up --build
  ```
- **Production Checklist:**
  - Set `ENVIRONMENT=production` and `DEBUG=false`.
  - Provide a strong `SECRET_KEY` and PostgreSQL `DATABASE_URL` via environment variables.
  - Restrict `CORS_ORIGINS` to trusted domains.
  - Run `python -m alembic upgrade head` before starting `uvicorn app.main:app --host 0.0.0.0 --port 8000`.

---

## 15. Troubleshooting

- **`python` not found:** Use `python3` (macOS/Linux) or `py` (Windows) to create `.venv`, then use `python` after activating `.venv`.
- **Wrong Python version:** Ensure Python 3.11+ is installed and used when creating `.venv`.
- **`.venv` not activating / PowerShell execution policy error:** Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` in PowerShell.
- **Dependencies installed globally / `ModuleNotFoundError` / `uvicorn` not found:** Activate `.venv`, verify `python -c "import sys; print(sys.executable)"`, and run `python -m pip install -e ".[dev]"`.
- **Database connection failure:** Check `DATABASE_URL` in `.env` and ensure PostgreSQL is running (or use `sqlite:///./app.db` for local quickstart).
- **Alembic migration errors:** Verify `DATABASE_URL` is reachable and all models are imported before running `autogenerate`.
- **Port already in use:** Pass `--port 8001` to Uvicorn or stop the process using port `8000`.
- **Tests failing:** Ensure you are running `python -m pytest` inside `.venv` from the project root.

---

## 16. Development Workflow

1. Open the project in your editor/terminal.
2. Activate `.venv`.
3. Verify the Python interpreter (`python -c "import sys; print(sys.executable)"`).
4. Install/sync dependencies (`python -m pip install -e ".[dev]"`).
5. Configure `.env` from `.env.example`.
6. Start the database (if using PostgreSQL).
7. Run migrations (`python -m alembic upgrade head`).
8. Start FastAPI (`python -m uvicorn app.main:app --reload`).
9. Run tests (`python -m pytest`).
10. Run lint, format, and type checks (`ruff check .`, `ruff format --check .`, `mypy app`).
11. Update `README.md` and `docs/*.md` before committing.

---

## 17. Documentation Maintenance

Keep `README.md` synchronized with the codebase. Whenever Python version, dependencies, folder structure, architecture, commands, environment variables, testing, or deployment change, update `README.md` in the same task.
