#!/usr/bin/env python3
"""
Name: sync_plugins.py
Purpose: Copy each app's Claude Code plugin from its repo into plugins/, so the
    marketplace teaches the same commands as the CLI that ships with the app.
    plugins/pyhive is written by pyhive's own docs workflow.
Created: 2026-12-24
Author: Michael K. Steinberg

Usage: python scripts/sync_plugins.py [--repos DIR]   (default: the folder holding this checkout)
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# plugin -> (the plugin in the app's repo, the CLI's README or None when the plugin has its own reference)
SOURCES = {
    "bluz": ("Bluz/plugin/bluz", None),
    "madash": ("madash/cli/madash/claude_plugin", "madash/cli/README.md"),
    "peekaboo": ("peek-a-boo/cli/peekaboo/claude_plugin", "peek-a-boo/cli/README.md"),
    "dapi": ("dapi/cli/dapi/claude_plugin", "dapi/cli/README.md"),
}
# This repo is public: the internal host, and a note to editors of the private source, stay out.
REPLACE = {"bluz.bis.net": "bluz.example.com"}
DROP_LINES_WITH = ("schedule-rules.ts",)


def public(text: str) -> str:
    for old, new in REPLACE.items():
        text = text.replace(old, new)
    lines = text.splitlines(keepends=True)
    return "".join(line for line in lines if not any(mark in line for mark in DROP_LINES_WITH))


def sync(name: str, repos: Path) -> None:
    source, readme = repos / SOURCES[name][0], SOURCES[name][1]
    target = ROOT / "plugins" / name
    for folder in ("skills", "hooks", ".claude-plugin"):
        shutil.rmtree(target / folder, ignore_errors=True)
    manifest = source / ".claude-plugin" / "plugin.json"
    files = {
        ".claude-plugin/plugin.json": manifest if manifest.exists() else source / "plugin.json"
    }
    for folder in ("skills", "hooks"):
        for path in sorted((source / folder).rglob("*")):
            if path.is_file():
                files[path.relative_to(source).as_posix()] = path
    if readme:
        files[f"skills/{name}/cli-reference.md"] = repos / readme
    for relative, path in files.items():
        copy = target / relative
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_text(public(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repos", type=Path, default=ROOT.parent)
    repos = parser.parse_args().repos
    for name in SOURCES:
        sync(name, repos)
        print(f"plugins/{name} copied from {SOURCES[name][0]}")


if __name__ == "__main__":
    main()
