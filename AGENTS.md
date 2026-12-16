# Agent instructions

Python 3.12+ desktop template: PySide6, SQLAlchemy 2.x, Alembic, pydantic-settings, Nuitka.

- Package manager: `uv` only. Never `pip`.
- Start every task with the `pyside6-starter` skill in `.agents/skills/`. It routes to the others.
- No hard-coded URLs, paths or credentials. Configuration comes from `AppSettings` (`APP_*` env vars).
- Qt imports only in `src/starter_app/ui/` and `__main__.py`.
- Verify before commit: `uv run ruff check . && uv run ruff format --check . && uv run ty check src tests scripts && uv run pytest`.
- Git: GitFlow (`feature/*` from `develop`, merge `--no-ff`). Conventional Commits in English.
