---
name: pyside6-starter
description: Entry point for starting or extending this PySide6 + SQLAlchemy + Nuitka desktop template. Routes to the right skill and lists the end-to-end workflow: configure database, add model and migration, add UI, test, build, release with GitFlow. Use when beginning a new feature in this repo or when unsure which skill applies.
---

# PySide6 starter workflow

This skill routes work. Load the specific skill only when its topic is needed.

| Task | Skill |
|---|---|
| Dependencies, tooling, `pyproject.toml`, env settings | `python-project-standards` |
| Windows, widgets, signals, background work | `pyside6-desktop-app` |
| Models, repositories, migrations, DB URLs | `sqlalchemy-data-access` |
| Executables and packaging | `nuitka-packaging` |

## Feature workflow

1. Branch: `git checkout -b feature/<short-name> develop`
2. Setup: `uv sync --all-extras --all-groups`
3. Data change: add model in `db/models.py`, repository in `db/repositories.py`, then `uv run alembic revision --autogenerate -m "..."` and review the file.
4. Logic: service or repository. No Qt imports.
5. UI: widget in `ui/`, wired in `__main__.py` or the parent window.
6. Tests: repository tests with `database` fixture; UI tests with `qtbot`.
7. Verify: `uv run ruff check . && uv run ruff format --check . && uv run ty check src tests scripts && uv run pytest`
8. Smoke run: `APP_DATABASE__URL=sqlite:///data/dev.db uv run alembic upgrade head && uv run app`
9. Commit with Conventional Commits (see below). Merge with `--no-ff` into `develop`.

## Git conventions

- Branches: `feature/*`, `fix/*`, `release/*`, `hotfix/*`. Work from `develop`. Release and hotfix merge into `main` and back into `develop`, then tag `vX.Y.Z`.
- Commit messages in English, Conventional Commits: `feat(db): ...`, `fix(ui): ...`, `build: ...`, `chore: ...`, `test: ...`, `docs: ...`, `refactor: ...`.
- Subject ≤ 72 chars, imperative mood. Body explains why.

## Configuration rules (apply everywhere)

- Nothing environment-specific in code: URLs, paths, credentials, feature flags come from `AppSettings`.
- Add a new setting: field in `config.py`, placeholder in `.env.example`, test in `tests/test_config.py`.

## Release

1. `release/vX.Y.Z` from `develop`. Bump `version` in `pyproject.toml` and `__version__` in `__init__.py`, run `uv lock`, and update `CHANGELOG.md`.
2. Run the full verification list (and a Nuitka build when shipping binaries).
3. Merge to `main` with `--no-ff`, tag `vX.Y.Z` and push the tag (triggers `.github/workflows/release.yml` to publish the GitHub Release from `CHANGELOG.md`), then merge `main` back to `develop` with `--no-ff`.
