# FastAPI Project Generator

Automated GitHub Actions generator that creates a brand-new GitHub repository containing a customized, validated copy of the reusable FastAPI modular monolith starter in `templates/fastapi-project/`.

## What This Generator Does

1. Accepts `project_name`, `python_version` (`3.11`, `3.12`, `3.13`), and `visibility` (`private` or `public`) via `workflow_dispatch`.
2. Validates inputs and normalizes the Python package name.
3. Copies `templates/fastapi-project/` and customizes `.python-version`, `pyproject.toml`, `Dockerfile`, `.github/workflows/ci.yml`, `.env.example`, `app/core/config.py`, and `README.md`.
4. Creates `.venv`, installs dependencies, and runs `ruff`, `mypy`, `pytest`, and a FastAPI startup check.
5. Creates the new GitHub repository using `REPO_CREATION_TOKEN` and pushes the validated project to `main`.

## How to Use GitHub Actions

1. Open this repository on GitHub.
2. Go to **Actions** → **Create FastAPI Project**.
3. Click **Run workflow**.
4. Enter `project_name` (e.g., `my-service`), select `python_version`, and select `visibility`.
5. Click **Run workflow**. When finished, open the new repository link in the workflow summary.

## Repository Structure

- `templates/fastapi-project/` — Complete reusable FastAPI starter template.
- `scripts/generate_project.py` — Input validation and template customization script.
- `.github/workflows/create-project.yml` — `workflow_dispatch` generator workflow.
- `docs/PROJECT_GENERATOR.md` — Generator architecture and execution flow.
- `docs/GITHUB_ACTIONS_SETUP.md` — `REPO_CREATION_TOKEN` setup and permissions.

## Configuring `REPO_CREATION_TOKEN`

See [docs/GITHUB_ACTIONS_SETUP.md](docs/GITHUB_ACTIONS_SETUP.md) for full instructions on creating a Personal Access Token (PAT) with `repo` / repository creation permissions and adding it as `REPO_CREATION_TOKEN` in **Settings → Secrets and variables → Actions**.

## Local Testing (Without Pushing to GitHub)

```bash
.venv/bin/python scripts/generate_project.py \
  --project-name sample-api \
  --python-version 3.12 \
  --output-dir /tmp/sample-api
```

## Maintaining the Template

- To update the FastAPI starter, edit files under `templates/fastapi-project/`.
- To add a new supported Python version, update `SUPPORTED_PYTHON_VERSIONS` in `scripts/generate_project.py` and the `options` list in `.github/workflows/create-project.yml`.
