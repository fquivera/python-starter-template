---
name: nuitka-packaging
description: Package Python desktop apps with Nuitka (onefile or standalone), including PySide6 plugin, SQLAlchemy dialects, data files and common build errors. Use when producing executables, adding build scripts, or debugging a frozen app that fails at runtime.
---

# Nuitka packaging

## Build

The project provides `scripts/build_nuitka.py`. Use it instead of hand-written commands.

```bash
uv sync --all-groups
uv run --group build python scripts/build_nuitka.py --mode onefile
uv run --group build python scripts/build_nuitka.py --mode standalone
```

Output goes to `dist/`. Binary name: `starter-app`.

## Requirements

- C compiler: `gcc` (Linux), MinGW64 or MSVC (Windows), Xcode CLT (macOS).
- Linux (both modes) requires `patchelf`. It is provided by the `build` dependency group (`patchelf` for `sys_platform == 'linux'`), so no system package is needed. Without it Nuitka fails with `requires 'patchelf'`.
- Build on the same OS and architecture you ship to. Nuitka does not cross-compile.
- Build from a clean environment: `uv sync --group build` only, no test tools.

## Flags that matter

| Flag | Why |
|---|---|
| `--enable-plugin=pyside6` | Copies Qt plugins, platforms and translations |
| `--onefile` / `--standalone` | Single binary vs folder |
| `--include-package=<pkg>` | Packages loaded dynamically are invisible to static analysis |
| `--nofollow-import-to=<mod>` | Keeps test and dev tools out of the binary |
| `--include-data-dir=<src>=<dst>` | Ships assets (icons, QSS, translations) |
| `--remove-output` | Cleans previous build directories |
| `--assume-yes-for-downloads` | Lets Nuitka fetch its dependencies unattended |

## Dynamic imports to include explicitly

- SQLAlchemy dialects: `sqlalchemy.dialects.sqlite`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.dialects.mysql`. Only include the dialects you support.
- DBAPI drivers: `psycopg`, `pymysql`. Include only when the matching extra is used.
- Pydantic settings: `pydantic_settings` and any `pydantic` plugin in use.
- Entry point modules must be importable as package modules, not loose scripts.

## Data files

- Runtime files (icons, QSS, `.env.example`) must be passed with `--include-data-files` or `--include-data-dir`.
- Locate them at runtime with `Path(__file__).parent`. In a onefile build, use `Path(sys.argv[0]).parent` only for user data, never for bundled assets.
- User data (SQLite file) belongs outside the bundle: use `QStandardPaths.AppDataLocation` or an env-configured path. Never write next to the executable under `Program Files`.

## Debugging a frozen build

1. Reproduce with the standalone build first. It is easier to inspect than onefile.
2. Run from a terminal to see tracebacks.
3. `ModuleNotFoundError` at runtime: add `--include-package` or `--include-module`.
4. Missing Qt platform plugin (`could not find or load the Qt platform plugin "xcb"`): confirm `--enable-plugin=pyside6` ran and the `platforms` folder exists in the output.
5. SQLAlchemy `NoSuchModuleError` for a dialect: include `sqlalchemy.dialects.<name>`.
6. Settings not read: `.env` is not bundled by default. Pass values through environment or ship a config file explicitly.

## Release checklist

- Version in `pyproject.toml` matches the tag.
- Build succeeds with no warnings about missing plugins.
- Launch the binary on a clean machine or VM. Confirm the window opens and DB writes persist across restarts.
- Keep the build log with the release artifact.
