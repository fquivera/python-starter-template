---
name: python-project-standards
description: Set up or review Python 3.12+ projects managed with uv, using src layout, pyproject.toml, ruff, ty and pytest. Use when creating a project, adding dependencies, configuring tooling, or fixing lint/type/test setup.
---

# Python project standards

## Rules

- Manage everything with `uv`. Never use `pip`, `pip install` or `requirements.txt`.
- Commands: `uv add <pkg>`, `uv add --dev <pkg>`, `uv add --group build <pkg>`, `uv sync --all-extras --all-groups`, `uv run <cmd>`.
- Commit `uv.lock`. Keep `.venv/` out of git.
- Use the latest stable release. Prefer LTS releases when the project offers them.
- `requires-python` pins the minimum (3.12+). Do not add version checks in code.
- Layout: `src/<package>/` for code, `tests/` for tests, `scripts/` for tooling.
- Build backend: hatchling. Declare packages explicitly under `[tool.hatch.build.targets.wheel]`.
- Optional drivers go in `[project.optional-dependencies]`. Dev tools go in `[dependency-groups]` (PEP 735).
- Configuration lives in `pyproject.toml`. Do not create `setup.cfg`, `setup.py`, `requirements*.txt`.

## Tooling

| Purpose | Tool | Command |
|---|---|---|
| Lint and format | ruff | `uv run ruff check . && uv run ruff format --check .` |
| Types | ty | `uv run ty check src tests scripts` |
| Tests | pytest | `uv run pytest` |

Ruff config: `line-length = 100`, `target-version = "py312"`, rule sets `E F W I B UP SIM RUF`.
Pytest config: `testpaths = ["tests"]`, `addopts = "-ra --strict-markers"`.

## Configuration from environment

- No credentials, hosts or paths in code. Load them with `pydantic-settings` (`BaseSettings`, prefix `APP_`, nested delimiter `__`).
- Commit `.env.example` with placeholders. Ignore `.env`.
- Tests must ignore local `.env`: instantiate settings with `_env_file=None` and set env with `monkeypatch`.

## Checklist before commit

1. `uv sync --all-extras --all-groups`
2. `uv run ruff check . && uv run ruff format --check .`
3. `uv run ty check src tests scripts`
4. `uv run pytest`
5. Run `git status`. No `.venv`, `.env`, `*.db`, `dist/` staged.

## Common mistakes

- Running `python` directly instead of `uv run python`.
- Editing `uv.lock` by hand. Use `uv lock` or `uv add`.
- `ty` rejects unknown `[tool.ty.*]` keys. Keep the `[tool.ty]` section empty unless a key is documented.
- Import name differs from distribution name (e.g. `pytest-qt` imports as `pytestqt`).
