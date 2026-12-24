"""
Name: options.py
Purpose: What command modules share: reading JSON and files, showing results,
         the --limit/--offset of every list and the --yes of every command that
         deletes something.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import typer

from .context import state
from .errors import EXIT_NOT_FOUND, EXIT_USAGE
from .output import abort, render

LIMIT_OPTION = typer.Option(
    None, "--limit", min=0, help="Cap the number of rows shown."
)
OFFSET_OPTION = typer.Option(
    None, "--offset", min=0, help="Skip this many rows before showing."
)
YES_OPTION = typer.Option(False, "--yes", "-y", help="Don't ask for confirmation.")


def confirm(question: str, *, yes: bool) -> None:
    """Ask before something is deleted or overwritten, unless --yes was passed.

    With --json, or with nobody there to answer, it stops and names --yes
    rather than go ahead or hang.
    """
    if yes:
        return
    needs_yes = f"{question} Nothing was changed: pass --yes to confirm."
    if state.as_json:
        abort(needs_yes, exit_code=EXIT_USAGE)
    try:
        agreed = typer.confirm(question, err=True)
    except typer.Abort:
        typer.echo(err=True)
        abort(needs_yes, exit_code=EXIT_USAGE)
    if not agreed:
        abort("Cancelled.")


def parse_json(value: str | None, *, what: str = "value") -> Any:
    """Parse an inline JSON string from a CLI option, aborting on bad input."""
    if value is None:
        return None
    try:
        return json.loads(value)
    except json.JSONDecodeError as exc:
        raise typer.BadParameter(f"Invalid JSON for {what}: {exc}") from exc


def read_json_file(path: Path, *, what: str = "file") -> Any:
    """Read and parse a JSON file; a missing or broken one is a styled error."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        abort(f"Could not read {what} {path}: {exc}")
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        abort(f"Invalid JSON in {what} {path}: {exc}")


def write_file(path: Path, data: str | bytes, *, what: str = "file") -> None:
    """Write text or bytes to a file; a failure is a styled error."""
    try:
        if isinstance(data, bytes):
            path.write_bytes(data)
        else:
            path.write_text(data, encoding="utf-8")
    except OSError as exc:
        abort(f"Could not write {what} {path}: {exc}")


def page(data: Any, limit: int | None, offset: int | None) -> Any:
    """The rows --limit/--offset ask for; anything but a list is left alone.

    Cut here: the servers answer the whole collection.
    """
    if not isinstance(data, list) or (limit is None and offset is None):
        return data
    start = offset or 0
    return data[start : None if limit is None else start + limit]


def show(
    data: Any,
    *,
    title: str | None = None,
    limit: int | None = None,
    offset: int | None = None,
) -> None:
    """Print API data, honouring the global --json flag."""
    render(page(data, limit, offset), as_json=state.as_json, title=title)


def merge_fields(*pairs: tuple[str, Any]) -> dict[str, Any]:
    """Build a payload dict from (key, value) pairs, dropping None values."""
    return {key: value for key, value in pairs if value is not None}


def find_by_id(
    items: list[dict[str, Any]], item_id: str, *, id_key: str = "id"
) -> dict[str, Any]:
    """Pick one item out of a collection, for a resource with no per-id route."""
    for item in items:
        if str(item.get(id_key)) == str(item_id):
            return item
    abort(f"No item with {id_key}={item_id!r} found.", exit_code=EXIT_NOT_FOUND)
