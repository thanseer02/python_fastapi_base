"""Generate a customized FastAPI project from templates/fastapi-project/."""

from __future__ import annotations

import argparse
import keyword
from pathlib import Path
import re
import shutil
import sys

SUPPORTED_PYTHON_VERSIONS: tuple[str, ...] = ("3.11", "3.12", "3.13")
REPO_NAME_PATTERN = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,99}$")
EXCLUDE_PATTERNS = shutil.ignore_patterns(
    ".venv",
    "venv",
    "__pycache__",
    "*.pyc",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    "*.egg-info",
    ".env",
    ".git",
    "*.db",
    "*.sqlite3",
)


def validate_project_name(name: str) -> str:
    """Validate that project_name is safe for GitHub repositories and paths."""
    cleaned = name.strip()
    if not cleaned or ".." in cleaned or "/" in cleaned or "\\" in cleaned:
        raise ValueError(f"Invalid project name: {name!r}")
    if not REPO_NAME_PATTERN.match(cleaned):
        raise ValueError(
            f"Project name {cleaned!r} must match ^[a-zA-Z0-9][a-zA-Z0-9._-]{{0,99}}$"
        )
    return cleaned


def normalize_package_name(project_name: str) -> str:
    """Normalize a repository name into a valid Python package identifier."""
    normalized = re.sub(r"[^a-zA-Z0-9_]", "_", project_name).lower()
    normalized = re.sub(r"_+", "_", normalized).strip("_")
    if not normalized or normalized[0].isdigit() or keyword.iskeyword(normalized):
        raise ValueError(
            f"Cannot normalize {project_name!r} into a valid Python identifier."
        )
    return normalized


def validate_python_version(version: str) -> str:
    """Validate that the requested Python version is explicitly supported."""
    cleaned = version.strip()
    if cleaned not in SUPPORTED_PYTHON_VERSIONS:
        supported = ", ".join(SUPPORTED_PYTHON_VERSIONS)
        raise ValueError(
            f"Unsupported Python version {cleaned!r}. Supported: {supported}"
        )
    return cleaned


def _replace_in_file(path: Path, replacements: list[tuple[str, str]]) -> None:
    content = path.read_text(encoding="utf-8")
    for old, new in replacements:
        content = content.replace(old, new)
    path.write_text(content, encoding="utf-8")


def generate_project(
    project_name: str,
    python_version: str,
    output_dir: Path,
    template_dir: Path,
) -> Path:
    """Copy the FastAPI template to output_dir and customize it."""
    repo_name = validate_project_name(project_name)
    _ = normalize_package_name(repo_name)
    py_ver = validate_python_version(python_version)
    py_tag = f"py{py_ver.replace('.', '')}"

    if not template_dir.is_dir():
        raise FileNotFoundError(f"Template directory not found: {template_dir}")

    if output_dir.exists():
        raise FileExistsError(f"Output directory already exists: {output_dir}")

    shutil.copytree(template_dir, output_dir, ignore=EXCLUDE_PATTERNS)

    # .python-version
    (output_dir / ".python-version").write_text(f"{py_ver}\n", encoding="utf-8")

    # pyproject.toml
    _replace_in_file(
        output_dir / "pyproject.toml",
        [
            ('name = "fastapi-base"', f'name = "{repo_name}"'),
            ('requires-python = ">=3.11"', f'requires-python = ">={py_ver}"'),
            ('target-version = "py311"', f'target-version = "{py_tag}"'),
            ('python_version = "3.11"', f'python_version = "{py_ver}"'),
        ],
    )

    # Dockerfile
    _replace_in_file(
        output_dir / "Dockerfile",
        [("FROM python:3.12-slim", f"FROM python:{py_ver}-slim")],
    )

    # CI workflow
    _replace_in_file(
        output_dir / ".github" / "workflows" / "ci.yml",
        [('python-version: "3.12"', f'python-version: "{py_ver}"')],
    )

    # .env.example & app/core/config.py
    _replace_in_file(
        output_dir / ".env.example",
        [("APP_NAME=fastapi-base", f"APP_NAME={repo_name}")],
    )
    _replace_in_file(
        output_dir / "app" / "core" / "config.py",
        [('app_name: str = Field(default="fastapi-base")', f'app_name: str = Field(default="{repo_name}")')],
    )

    # README.md
    _replace_in_file(
        output_dir / "README.md",
        [
            ("# FastAPI Base", f"# {repo_name}"),
            ("fastapi-base", repo_name),
            ("3.15.2", py_ver),
            (">=3.11", f">={py_ver}"),
            ("Python 3.11+", f"Python {py_ver}+"),
        ],
    )

    validate_generated_project(output_dir, repo_name, py_ver)
    return output_dir


def validate_generated_project(
    output_dir: Path, project_name: str, python_version: str
) -> None:
    """Verify the generated project meets all separation and content rules."""
    readme_text = (output_dir / "README.md").read_text(encoding="utf-8")

    required_terms = [project_name, python_version, ".venv", "uvicorn", "pytest", "alembic"]
    for term in required_terms:
        if term not in readme_text:
            raise ValueError(f"Generated README.md is missing required term: {term!r}")

    forbidden_terms = ["REPO_CREATION_TOKEN", "create-project.yml", "fastapi-base"]
    for term in forbidden_terms:
        if term in readme_text:
            raise ValueError(f"Generated README.md contains forbidden term: {term!r}")

    if (output_dir / "scripts" / "generate_project.py").exists():
        raise ValueError("Generator script must not be present in generated project.")
    if (output_dir / ".github" / "workflows" / "create-project.yml").exists():
        raise ValueError("Generator workflow must not be present in generated project.")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a customized FastAPI project from templates/fastapi-project."
    )
    parser.add_argument("--project-name", required=True, help="Target repository/project name")
    parser.add_argument(
        "--python-version",
        required=True,
        choices=SUPPORTED_PYTHON_VERSIONS,
        help="Target Python version",
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        type=Path,
        help="Destination directory for the generated project",
    )
    parser.add_argument(
        "--template-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "templates" / "fastapi-project",
        help="Path to the FastAPI template directory",
    )
    args = parser.parse_args()

    try:
        out = generate_project(
            project_name=args.project_name,
            python_version=args.python_version,
            output_dir=args.output_dir,
            template_dir=args.template_dir,
        )
    except (ValueError, FileNotFoundError, FileExistsError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Generated project at: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
