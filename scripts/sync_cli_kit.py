#!/usr/bin/env python3
"""
Name: sync_cli_kit.py
Purpose: Copy the shared CLI code (cli-kit/kit) into each Hive-org CLI, as its
    `_kit` package, together with the tests every CLI runs on it. See
    cli-kit/README.md for why it is copied rather than installed.
Created: 2026-12-24
Author: Michael K. Steinberg

Usage: python scripts/sync_cli_kit.py [--check] [--repos DIR]   (default: the folder holding this checkout)
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "cli-kit" / "kit"
TESTS = ROOT / "cli-kit" / "tests"
# CLI -> its folder in the app's repo; the package has the CLI's name.
CLIS = {
    "bluz": "Bluz/cli",
    "madash": "madash/cli",
    "peekaboo": "peek-a-boo/cli",
    "dapi": "dapi/cli",
}
HASHES = "SHA256SUMS"


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def wanted(name: str) -> dict[str, str]:
    """Path in the CLI's folder -> content."""
    kit = {path.name: path.read_text(encoding="utf-8") for path in sorted(KIT.glob("*.py"))}
    sums = "".join(f"{digest(text)}  {file}\n" for file, text in kit.items())
    files = {f"{name}/_kit/{file}": text for file, text in {**kit, HASHES: sums}.items()}
    for path in sorted(TESTS.glob("*.py")):
        files[f"tests/{path.name}"] = path.read_text(encoding="utf-8").replace("__cli__", name)
    return files


def stale(name: str, cli: Path) -> list[Path]:
    """Files that differ from the source, and ones the source no longer has."""
    files = wanted(name)
    changed = [
        cli / file
        for file, text in files.items()
        if not (cli / file).is_file() or (cli / file).read_text(encoding="utf-8") != text
    ]
    extra = [p for p in (cli / name / "_kit").glob("*.py") if f"{name}/_kit/{p.name}" not in files]
    return changed + extra


def sync(name: str, cli: Path) -> None:
    for path in stale(name, cli):
        text = wanted(name).get(path.relative_to(cli).as_posix())
        if text is None:
            path.unlink()
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="only report; exit 1 when stale")
    parser.add_argument("--repos", type=Path, default=ROOT.parent)
    args = parser.parse_args()
    found = 0
    for name, folder in CLIS.items():
        cli = args.repos / folder
        if not cli.is_dir():
            print(f"{name}: no checkout at {cli}, skipped")
            continue
        paths = stale(name, cli)
        found += len(paths)
        if not args.check:
            sync(name, cli)
        print(f"{name}: {len(paths)} file(s) {'stale' if args.check else 'updated'}")
        for path in paths:
            print(f"  {path}")
    return 1 if args.check and found else 0


if __name__ == "__main__":
    sys.exit(main())
