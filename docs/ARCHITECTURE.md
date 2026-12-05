# Architecture

## Overview

This project is a **modular monolith** built with FastAPI. It separates concerns into distinct layers so that business logic, HTTP transport, and persistence remain decoupled and testable.

## Directory Responsibilities

- `app/main.py`: FastAPI application factory, middleware, exception handlers, and router registration.
- `app/api/`: Versioned API routers (`v1/router.py`), endpoint handlers (`v1/endpoints/`), and shared API dependencies (`dependencies.py`).
- `app/core/`: Cross-cutting concerns—`config.py` (settings), `logging.py`, `exceptions.py`, and `security.py`.
- `app/database/`: SQLAlchemy 2.x `Base`, engine/session management (`session.py`), and Alembic `migrations/`.
- `app/models/`: SQLAlchemy ORM models.
- `app/schemas/`: Pydantic v2 request/response schemas.
- `app/repositories/`: Data access classes encapsulating SQLAlchemy queries.
- `app/services/`: Business logic and orchestration.
- `app/dependencies/`: Reusable dependency providers.
- `app/integrations/`: Third-party API clients.
- `app/modules/`: Self-contained feature modules for future domain expansion.
- `app/utils/`: Pure, stateless utility helpers.

## Request & Response Lifecycle

1. **Client** sends an HTTP request to `/api/v1/...`.
2. **API Router** matches the route and validates input via **Pydantic Schemas**.
3. **Dependencies** inject `Settings`, `Session`, or services.
4. **Service** executes business logic and calls **Repository** methods.
5. **Repository** queries/persists via **SQLAlchemy** and returns domain data.
6. **Service** returns a **Response Schema** (or domain object) to the **API Router**, which serializes the JSON response.
