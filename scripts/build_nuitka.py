"""Build the desktop application with Nuitka.

Usage:
    uv run --group build python scripts/build_nuitka.py --mode onefile
    uv run --group build python scripts/build_nuitka.py --mode standalone
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRY_POINT = ROOT / "src" / "starter_app" / "__main__.py"
OUTPUT_NAME = "starter-app"

INCLUDED_PACKAGES = [
    "starter_app",
    "sqlalchemy.dialects.sqlite",
    "pydantic_settings",
]
EXCLUDED_MODULES = ["pytest", "pytestqt", "ruff", "ty"]


def build_command(mode: str, output_dir: Path) -> list[str]:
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
    command += [f"--include-package={name}" for name in INCLUDED_PACKAGES]
    command += [f"--nofollow-import-to={name}" for name in EXCLUDED_MODULES]
    command.append(str(ENTRY_POINT))
    return command


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--mode", choices=["onefile", "standalone"], default="onefile")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    command = build_command(args.mode, args.output_dir)
    print("Running:", " ".join(command))
    return subprocess.run(command, cwd=ROOT, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
