# MASTER_PROMPT.md

Reusable instructions and engineering standards for all development and AI-assisted tasks in this repository.

## 1. Architecture Rules

- Follow the modular monolith layered architecture:
  `Client -> API Router -> Schema Validation -> Service -> Repository -> Database`
- **API layer (`app/api/`)**: HTTP routes, request parsing, response formatting. No business logic, no direct DB queries.
- **Schema layer (`app/schemas/`)**: Pydantic request/response validation. Never use schemas as ORM models.
- **Service layer (`app/services/`)**: Business logic and orchestration. Never depend on HTTP request objects.
- **Repository layer (`app/repositories/`)**: Database access and persistence. Never return HTTP responses.
- **Model layer (`app/models/`)**: SQLAlchemy 2.x ORM entities.
- **Core layer (`app/core/`)**: Configuration, security, logging, and exception handling.
- **Integration layer (`app/integrations/`)**: External APIs and third-party services.
- **Module layer (`app/modules/`)**: Independent domain feature modules.

## 2. Virtual Environment Rules

- All Python commands (`uvicorn`, `pytest`, `alembic`, `ruff`, `mypy`) must run inside `.venv`.
- Never install dependencies globally or use `sudo pip`.
- Always verify `python -c "import sys; print(sys.executable)"` points to `.venv` before running commands.

## 3. Coding & Testing Standards

- Use type hints everywhere and keep code PEP 8 compliant.
- Run `python -m ruff check .`, `python -m ruff format --check .`, `python -m mypy app`, and `python -m pytest` before completing any task.
- Write unit tests in `tests/unit/` and integration tests in `tests/integration/`.
- Never log passwords, tokens, or secrets.

## 4. Documentation Requirements

- Update relevant Markdown files in `docs/` and `README.md` whenever architecture, APIs, configuration, or workflows change.
- Record significant technical decisions in `docs/decisions/` using `docs/decisions/TEMPLATE.md`.
