#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import subprocess
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def nested_git_dirs() -> list[Path]:
    return sorted(path for path in ROOT.glob("*/.git") if path.is_dir())


def run(command: list[str], dry_run: bool) -> None:
    if dry_run:
        print("[dry-run]", " ".join(command))
        return
    subprocess.run(command, cwd=ROOT, check=True)


def archive_nested_git(dry_run: bool) -> None:
    targets = nested_git_dirs()
    if not targets:
        print("No nested .git directories found.")
        return
    stamp = time.strftime("%Y%m%d%H%M%S")
    backup_root = ROOT / ".monorepo-backup" / stamp
    if dry_run:
        print(f"[dry-run] mkdir -p {backup_root}")
    else:
        backup_root.mkdir(parents=True, exist_ok=True)
    for git_dir in targets:
        module = git_dir.parent.name
        dest = backup_root / f"{module}.git"
        if dry_run:
            print(f"[dry-run] move {git_dir} -> {dest}")
        else:
            shutil.move(str(git_dir), str(dest))


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare MGMT-Paper-Skills as a single monorepo.")
    parser.add_argument("--init-root", action="store_true", help="Run git init at the project root.")
    parser.add_argument("--archive-nested-git", action="store_true", help="Move child .git directories into .monorepo-backup/<timestamp>.")
    parser.add_argument("--yes", action="store_true", help="Apply changes. Without this flag the script is a dry run.")
    args = parser.parse_args()

    dry_run = not args.yes
    if args.init_root:
        run(["git", "init"], dry_run)
    if args.archive_nested_git:
        archive_nested_git(dry_run)
    if not args.init_root and not args.archive_nested_git:
        for path in nested_git_dirs():
            print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
