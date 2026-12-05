# Database Guide

## SQLAlchemy 2.x Setup

- `app/database/base.py` defines `Base(DeclarativeBase)`.
- `app/database/session.py` configures `engine`, `SessionLocal`, and `get_db()`.
- Never call `Base.metadata.create_all()` in production startup; use Alembic migrations instead.

## Repositories & Transactions

- Encapsulate all database queries in `app/repositories/`.
- Inject `Session` via FastAPI dependencies (`get_db_session`).
- Commit or roll back transactions explicitly at the service/unit-of-work boundary.

## Alembic Migrations

Create a new migration after adding or modifying models in `app/models/`:

```bash
python -m alembic revision --autogenerate -m "describe_change"
```

Apply migrations:

```bash
python -m alembic upgrade head
```

Rollback one migration:

```bash
python -m alembic downgrade -1
```
