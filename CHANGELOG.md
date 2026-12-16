# Changelog

All notable changes to this project are documented here.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

## [0.1.2] - 2026-12-16

### Changed

- Updated `astral-sh/setup-uv` in CI to `v10.4.2` (pinned by commit SHA).
- Updated locked tooling dependencies: `nuitka` 4.4.2, `ty` 1.3.0.

## [0.1.1] - 2026-12-16

### Added

- MIT license (`LICENSE`) and pull request template (`.github/pull_request_template.md`).
- GitHub Actions CI workflow (`lint, types and tests` on Python 3.12 with Alembic migration verification, plus Python 3.13 and 3.14 compatibility matrix).
- Dependabot configuration targeting `develop` with 7-day cooldown and risk-grouped updates (`github-actions`, `runtime`, `build-tooling`, `dev-tooling`).

### Changed

- Pinned GitHub Actions (`actions/checkout` v7.0.1, `astral-sh/setup-uv` v7) by commit SHA.
- Updated locked dependencies: `sqlalchemy` 2.1.10, `ty` 1.2.0, `zstandard` 0.26.0.
- Aligned `uv run ty check src tests scripts` across `AGENTS.md` and agent skills.

## [0.1.0] - 2026-12-03

### Added

- Project scaffold on `src/` layout, managed with uv (`uv.lock` committed).
- Environment-driven configuration (`AppSettings`, `APP_*` variables, nested `DATABASE__*`).
- Database layer: SQLAlchemy 2.x engine factory, session per operation, `Note` model and `NoteRepository`.
- Alembic migrations reading the URL from settings; initial `notes` revision.
- PySide6 main window with add and delete notes; `app` console entry point.
- Nuitka build script (`scripts/build_nuitka.py`) for onefile and standalone builds, with opt-in database drivers.
- Agent skills under `.agents/skills/` and project instructions in `AGENTS.md`.
- Tests: configuration, repository and Qt window (offscreen).
