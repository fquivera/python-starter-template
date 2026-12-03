"""Build the desktop application with Nuitka.

Usage:
    uv run --group build python scripts/build_nuitka.py --mode onefile
    uv run --group build python scripts/build_nuitka.py --mode standalone \
        --databases sqlite postgres
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "starter_app"
PACKAGE_DIR = ROOT / "src" / PACKAGE
OUTPUT_NAME = "starter-app"

INCLUDED_PACKAGES = [
    PACKAGE,
    "pydantic_settings",
]

DATABASE_MODULES: dict[str, list[str]] = {
    "sqlite": ["sqlalchemy.dialects.sqlite"],
    "postgres": ["sqlalchemy.dialects.postgresql", "psycopg"],
    "mysql": ["sqlalchemy.dialects.mysql", "pymysql"],
}

ALWAYS_EXCLUDED = [
    "pytest",
    "pytestqt",
    "ruff",
    "ty",
    "sqlalchemy.testing",
    "sqlalchemy.dialects.sqlite.provision",
]


def excluded_modules(databases: list[str]) -> list[str]:
    unused = [
        module
        for name, modules in DATABASE_MODULES.items()
        if name not in databases
        for module in modules
    ]
    return ALWAYS_EXCLUDED + unused


def included_packages(databases: list[str]) -> list[str]:
    selected = [module for name in databases for module in DATABASE_MODULES[name]]
    return INCLUDED_PACKAGES + selected


def build_command(mode: str, output_dir: Path, databases: list[str]) -> list[str]:
    command = [
        sys.executable,
        "-m",
        "nuitka",
        "--assume-yes-for-downloads",
        "--enable-plugin=pyside6",
        "--remove-output",
        f"--output-dir={output_dir}",
        f"--output-filename={OUTPUT_NAME}",
        f"--product-name={OUTPUT_NAME}",
        "--onefile" if mode == "onefile" else "--standalone",
    ]
    command += [f"--include-package={name}" for name in included_packages(databases)]
    command += [f"--nofollow-import-to={name}" for name in excluded_modules(databases)]
    command.append(str(PACKAGE_DIR))
    return command


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--mode", choices=["onefile", "standalone"], default="onefile")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    parser.add_argument(
        "--databases",
        nargs="+",
        choices=sorted(DATABASE_MODULES),
        default=["sqlite"],
        help="database backends to bundle; the others are excluded",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    command = build_command(args.mode, args.output_dir, args.databases)
    print("Running:", " ".join(command))
    return subprocess.run(command, cwd=ROOT, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
