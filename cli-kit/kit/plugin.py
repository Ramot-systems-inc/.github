"""
Name: plugin.py
Purpose: `<app> plugin install`: lay out the Claude Code plugin (the /<app> skill)
         that ships inside this wheel as a local marketplace, and install it with
         the `claude` CLI. The plugin comes with the CLI, so the two always match.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import json
import shutil
import subprocess
from importlib import metadata, resources
from pathlib import Path

import typer

from .._app import APP
from .output import success, warn

app = typer.Typer(
    help=f"The {APP.name} Claude Code plugin (the /{APP.name} skill).",
    no_args_is_help=True,
)

MARKETPLACE = APP.name
PLUGIN = APP.name


def marketplace_dir() -> Path:
    return Path(typer.get_app_dir(APP.name)) / "claude-marketplace"


def cli_reference() -> str:
    """The CLI's README (its command table), from the installed wheel's metadata."""
    try:
        readme = str(metadata.metadata(APP.name).json.get("description") or "")
    except metadata.PackageNotFoundError:
        readme = ""
    if not readme.strip():
        return (
            f"# {APP.name} CLI\n\n"
            f"Run `{APP.name} --help` and `{APP.name} <group> --help`.\n"
        )
    return readme


def build_marketplace(target: Path) -> Path:
    """Write the marketplace: .claude-plugin/marketplace.json + the plugin."""
    source = resources.files(f"{APP.name}.claude_plugin")
    shutil.rmtree(target, ignore_errors=True)
    plugin_dir = target / PLUGIN
    (target / ".claude-plugin").mkdir(parents=True)
    (plugin_dir / ".claude-plugin").mkdir(parents=True)
    (plugin_dir / "skills" / PLUGIN).mkdir(parents=True)
    (plugin_dir / "hooks").mkdir(parents=True)

    (target / ".claude-plugin" / "marketplace.json").write_text(
        source.joinpath("marketplace.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    manifest = json.loads(source.joinpath("plugin.json").read_text(encoding="utf-8"))
    manifest["version"] = APP.version
    (plugin_dir / ".claude-plugin" / "plugin.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    skill = source.joinpath("skills", PLUGIN, "SKILL.md").read_text(encoding="utf-8")
    (plugin_dir / "skills" / PLUGIN / "SKILL.md").write_text(skill, encoding="utf-8")
    (plugin_dir / "skills" / PLUGIN / "cli-reference.md").write_text(
        cli_reference(), encoding="utf-8"
    )
    hook = source.joinpath("hooks", f"ensure-{PLUGIN}.js").read_text(encoding="utf-8")
    (plugin_dir / "hooks" / f"ensure-{PLUGIN}.js").write_text(hook, encoding="utf-8")
    # The SessionStart hook installs this same CLI version when it's missing.
    (plugin_dir / "version.json").write_text(
        json.dumps({"version": APP.version}) + "\n", encoding="utf-8"
    )
    return target


def _claude(executable: str, *args: str) -> bool:
    # The resolved path, not bare "claude": on Windows it is a .cmd/.exe shim.
    return subprocess.run([executable, "plugin", *args], check=False).returncode == 0


@app.command()
def install() -> None:
    """Install this CLI's skill into Claude Code."""
    target = build_marketplace(marketplace_dir())
    claude = shutil.which("claude")
    if not claude:
        warn("`claude` is not on PATH. Install the plugin from Claude Code with:")
        typer.echo(f"claude plugin marketplace add {target}")
        typer.echo(f"claude plugin install {PLUGIN}@{MARKETPLACE}")
        return
    if not _claude(claude, "marketplace", "update", MARKETPLACE):
        _claude(claude, "marketplace", "add", str(target))
    if not _claude(claude, "install", f"{PLUGIN}@{MARKETPLACE}"):
        raise typer.Exit(1)
    success(
        f"Installed Claude Code plugin {PLUGIN}@{MARKETPLACE}: restart Claude Code."
    )


@app.command()
def uninstall() -> None:
    """Remove this CLI's skill from Claude Code."""
    claude = shutil.which("claude")
    if not claude:
        warn(
            f"`claude` is not on PATH. Run: claude plugin uninstall {PLUGIN}@{MARKETPLACE}"
        )
        return
    ok = _claude(claude, "uninstall", f"{PLUGIN}@{MARKETPLACE}")
    _claude(claude, "marketplace", "remove", MARKETPLACE)
    shutil.rmtree(marketplace_dir(), ignore_errors=True)
    if not ok:
        raise typer.Exit(1)
    success(f"Removed {PLUGIN}@{MARKETPLACE}.")
