# Changelog

All notable changes to this project are documented here.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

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
