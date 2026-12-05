# Project Generator Architecture

## Execution Flow

1. **Trigger:** `.github/workflows/create-project.yml` (`workflow_dispatch`).
2. **Validation & Templating:** `scripts/generate_project.py` validates `project_name` (no path traversal, valid GitHub repo name, normalizable to a Python identifier) and `python_version` (`3.11`, `3.12`, `3.13`).
3. **Isolation:** Copies `templates/fastapi-project/` to `${{ runner.temp }}/generated-project`, excluding `.venv`, `.env`, caches, and `.git`.
4. **Verification:** Creates `.venv` inside the generated project, installs `.[dev]`, and runs `ruff check .`, `ruff format --check .`, `mypy app`, `pytest`, and a FastAPI `TestClient` `/api/v1/health` check.
5. **Repository Creation & Push:** Checks that `${OWNER}/${PROJECT_NAME}` does not already exist, creates it with `REPO_CREATION_TOKEN`, removes `.venv`/caches, commits, and pushes to `main`.
