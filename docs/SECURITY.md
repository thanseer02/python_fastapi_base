# Security Guidelines

## Secrets & Environment Configuration

- Never commit `.env` or real credentials to Git.
- Use `.env.example` with safe placeholder values.
- Load all secrets via `pydantic-settings` in `app/core/config.py`.

## Authentication & Authorization Foundations

- `app/core/security.py` provides `hash_password`, `verify_password` (PBKDF2-HMAC-SHA256), and `generate_token`.
- Keep authentication (who the user is) separate from authorization (what they can do).

## CORS

- Configure allowed origins explicitly via `CORS_ORIGINS` in `.env`; avoid `["*"]` in production.

## Safe Logging & Error Responses

- Never log passwords, tokens, or `SECRET_KEY`.
- Unhandled exceptions return a generic `500` message to clients while logging the stack trace on the server.
