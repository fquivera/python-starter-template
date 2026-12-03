# Python PySide6 Starter Template

Plantilla base para aplicaciones de escritorio con **Python 3.12+**, **PySide6**, **SQLAlchemy 2.x**, **Alembic** y empaquetado con **Nuitka**.

Sin credenciales ni rutas de base de datos en el código: todo se configura por entorno.

## Requisitos

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Compilador C para Nuitka (`gcc` en Linux, MSVC o MinGW en Windows)


## Inicio rápido

```bash
cp .env.example .env
uv sync --all-extras
uv run app
uv run pytest
```

## Configuración de base de datos

La URL se lee de `APP_DATABASE__URL` (ver `.env.example`). Cualquier dialecto SQLAlchemy soportado funciona:

| Motor      | Ejemplo de URL                                         | Extra de dependencias |
|------------|--------------------------------------------------------|-----------------------|
| SQLite     | `sqlite:///data/app.db`                                | incluido              |
| PostgreSQL | `postgresql+psycopg://user:pass@host:5432/db`          | `postgres`            |
| MySQL      | `mysql+pymysql://user:pass@host:3306/db`               | `mysql`               |

Instalar el extra necesario: `uv sync --extra postgres`.

## Migraciones

```bash
uv run alembic revision --autogenerate -m "describe change"
uv run alembic upgrade head
```

## Empaquetado

```bash
uv run python scripts/build_nuitka.py --mode onefile
```

Salida en `dist/`.

## Estructura

```
src/starter_app/
  config.py        # Settings por entorno (pydantic-settings)
  db/              # Engine, sesiones, modelos, repositorios
  services/        # Lógica de negocio, sin Qt
  ui/              # Ventanas, modelos de vista, workers
alembic/           # Migraciones
scripts/           # Build y utilidades
tests/             # pytest + pytest-qt
.agents/skills/    # Skills para agentes (OpenCode, Claude Code, Antigravity)
```

## Flujo de ramas (GitFlow)

- `main`: solo versiones publicadas (tags `vX.Y.Z`).
- `develop`: integración.
- `feature/*`, `release/*`, `hotfix/*`.

Commits en [Conventional Commits](https://www.conventionalcommits.org/).

## Licencia

MIT. Ver [LICENSE](LICENSE).
