# API Conventions

## Versioning & Routing

- All API endpoints are prefixed with `/api/v1` (configured via `API_V1_PREFIX`).
- Feature routers are registered in `app/api/v1/router.py`.

## Request & Response Schemas

- Every endpoint must declare explicit Pydantic request/response schemas from `app/schemas/`.
- Never return raw SQLAlchemy ORM models directly from routes.

## HTTP Status Codes

- `200 OK`: Successful read or update.
- `201 Created`: Resource created.
- `204 No Content`: Successful deletion.
- `400 Bad Request` / `422 Unprocessable Entity`: Validation or domain error.
- `503 Service Unavailable`: Dependency (e.g., database) unavailable.

## Pagination

- Use `PaginationParams` (`page`, `page_size`) and `PaginatedResponse[T]` from `app/schemas/common.py` for collection endpoints.

## Error Format

All errors return a consistent JSON envelope:

```json
{
  "error": {
    "code": "error_code",
    "message": "Human-readable description."
  }
}
```
