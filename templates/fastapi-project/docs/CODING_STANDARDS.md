# Coding Standards

## Naming Conventions

- **Modules & files:** `snake_case.py`
- **Classes & Pydantic schemas:** `PascalCase`
- **Functions, methods, variables:** `snake_case`
- **Constants:** `UPPER_SNAKE_CASE`

## Type Hints & Docstrings

- All functions, methods, and class attributes must have explicit type hints.
- Add concise docstrings to all public modules, classes, and functions.

## Import Rules

- Group imports in standard Ruff/isort order: standard library, third-party, local `app.*`.
- Avoid circular imports by respecting layer boundaries (`api -> services -> repositories -> database/models`).

## Error Handling & Logging

- Raise `AppError` (or subclasses) from services for expected domain/business errors.
- Never use `print()` in application code; use `get_logger(__name__)` from `app.core.logging`.

## Code Quality

- Format and lint with Ruff (`python -m ruff check .` and `python -m ruff format --check .`).
- Type-check with mypy (`python -m mypy app`).
