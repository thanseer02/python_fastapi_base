#!/usr/bin/env bash
set -euo pipefail

# Required environment variables:
#   BRANCH, PROJECT_NAME, REPO_NAME, PYTHON_VERSION, USER_NAME, TOKEN

for var in BRANCH PROJECT_NAME REPO_NAME PYTHON_VERSION USER_NAME TOKEN; do
  if [ -z "${!var:-}" ]; then
    echo "::error::Missing required environment variable: ${var}"
    exit 1
  fi
done

if ! [[ "${BRANCH}" =~ ^[a-zA-Z0-9._/-]+$ ]] || [[ "${BRANCH}" == *".."* ]]; then
  echo "::error::Invalid branch name: ${BRANCH}"
  exit 1
fi

export GH_TOKEN="${TOKEN}"

# Verify TOKEN authenticates and matches USER_NAME
ACTUAL_USER="$(gh api user --jq '.login')"
if [ "${ACTUAL_USER}" != "${USER_NAME}" ]; then
  echo "::error::Authenticated GitHub user (${ACTUAL_USER}) does not match USER_NAME (${USER_NAME})."
  exit 1
fi

# Ensure target repository does not already exist
if gh repo view "${USER_NAME}/${REPO_NAME}" >/dev/null 2>&1; then
  echo "::error::Repository ${USER_NAME}/${REPO_NAME} already exists. Aborting."
  exit 1
fi

WORK_DIR="$(mktemp -d)"
OUTPUT_DIR="${WORK_DIR}/${REPO_NAME}"
trap 'rm -rf "${WORK_DIR}"' EXIT

# Generate customized project from templates/fastapi-project/
python scripts/generate_project.py \
  --project-name "${PROJECT_NAME}" \
  --python-version "${PYTHON_VERSION}" \
  --output-dir "${OUTPUT_DIR}"

# Create temporary .venv, install dependencies, and run all checks
cd "${OUTPUT_DIR}"
python -m venv .venv
.venv/bin/python -c "import sys; assert '.venv' in sys.executable, sys.executable"
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e ".[dev]"

.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
.venv/bin/python -m mypy app
.venv/bin/python -m pytest
.venv/bin/python -c "from fastapi.testclient import TestClient; from app.main import app; c = TestClient(app); r = c.get('/api/v1/health'); assert r.status_code == 200, r.text"

# Remove .venv and caches before initializing Git
rm -rf .venv .pytest_cache .ruff_cache .mypy_cache ./*.egg-info

# Create target repository and push without embedding TOKEN in remote URL
gh repo create "${USER_NAME}/${REPO_NAME}" --private

git init -b "${BRANCH}"
git config user.name "${USER_NAME}"
git config user.email "${USER_NAME}@users.noreply.github.com"
git add .
git commit -m "chore: initial project generated from fastapi-base"
git remote add origin "https://github.com/${USER_NAME}/${REPO_NAME}.git"

AUTH_HEADER="$(printf "x-access-token:%s" "${TOKEN}" | base64 | tr -d '\n')"
git -c "http.extraheader=AUTHORIZATION: basic ${AUTH_HEADER}" push -u origin "${BRANCH}"

if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  {
    echo "## FastAPI Project Generated"
    echo ""
    echo "- **Project Name:** \`${PROJECT_NAME}\`"
    echo "- **Repository:** [${USER_NAME}/${REPO_NAME}](https://github.com/${USER_NAME}/${REPO_NAME})"
    echo "- **Branch:** \`${BRANCH}\`"
    echo "- **Python Version:** \`${PYTHON_VERSION}\`"
    echo "- **Validation:** Ruff, mypy, pytest, and FastAPI startup checks passed"
  } >> "${GITHUB_STEP_SUMMARY}"
fi
