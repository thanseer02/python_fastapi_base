# GitHub Actions & Token Setup

## Why `REPO_CREATION_TOKEN` Is Required

The default `GITHUB_TOKEN` is scoped to the current repository and cannot create new repositories in your account or organization.

## Creating the Token

1. Go to GitHub **Settings → Developer settings → Personal access tokens**.
2. Create a **Fine-grained token** (or Classic PAT with `repo` scope) with permission to **create repositories** and **read/write repository contents** for your account/organization.
3. Copy the token value.

## Adding the Repository Secret

1. Open this generator repository on GitHub.
2. Go to **Settings → Secrets and variables → Actions**.
3. Click **New repository secret**.
4. Name: `REPO_CREATION_TOKEN`
5. Value: paste your token and save.

## Troubleshooting

- **`REPO_CREATION_TOKEN secret is not configured`:** Add the secret in repository settings.
- **`Repository already exists`:** Choose a different `project_name`; the workflow never overwrites existing repositories.
- **Permission denied on push:** Ensure the token has write/admin permissions to create and push to new repositories.
