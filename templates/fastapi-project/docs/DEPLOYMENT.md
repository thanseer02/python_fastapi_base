# Deployment Guide

## Production Configuration

Set `ENVIRONMENT=production`, `DEBUG=false`, a strong `SECRET_KEY`, explicit `CORS_ORIGINS`, and a PostgreSQL `DATABASE_URL` via environment variables.

## Docker

Build and run with Docker Compose (includes PostgreSQL):

```bash
cp .env.example .env
docker compose up --build
```

Local development with `.venv` does not require Docker.

## Database Migrations

Run migrations before starting or rolling out a new release:

```bash
python -m alembic upgrade head
```

## Deployment Checklist

- [ ] `DEBUG=false` and `ENVIRONMENT=production`
- [ ] Strong `SECRET_KEY` set via secret manager/env
- [ ] `CORS_ORIGINS` restricted to trusted domains
- [ ] `alembic upgrade head` executed
- [ ] `/api/v1/health` and `/api/v1/health/ready` verified
