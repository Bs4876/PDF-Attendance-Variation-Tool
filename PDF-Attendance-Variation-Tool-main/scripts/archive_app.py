"""Archive the original `app/` directory by moving it to `archive/app_backup_<timestamp>`.

Usage (PowerShell):

& "C:/Program Files/Python312/python.exe" scripts/archive_app.py --dry-run

Run without --dry-run to actually move the folder.
"""
from __future__ import annotations

import argparse
import shutil
from datetime import datetime
from pathlib import Path
import sys


def archive_app(root: Path, dry_run: bool = True) -> int:
    app_dir = root / "app"
    if not app_dir.exists():
        print(f"No 'app' directory found at {app_dir}. Nothing to do.")
        return 0

    archive_root = root / "archive"
    archive_root.mkdir(exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = archive_root / f"app_backup_{ts}"

    if dry_run:
        print(f"Dry run: would move {app_dir} -> {dest}")
        return 0

    try:
        shutil.move(str(app_dir), str(dest))
        print(f"Moved {app_dir} -> {dest}")
        return 0
    except Exception as exc:  # pragma: nocover - simple CLI wrapper
        print(f"Failed to move {app_dir} -> {dest}: {exc}")
        return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Archive the original 'app' directory.")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done without making changes")
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parents[1]
    return archive_app(root, dry_run=args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
