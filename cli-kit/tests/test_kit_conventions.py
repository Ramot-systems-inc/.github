"""
Name: test_kit_conventions.py
Purpose: What every Hive-org CLI does the same way: --limit/--offset on every
         list, --yes on every command that deletes, one shape for errors, one
         meaning per exit code. Also that `_kit` is the shared code, unedited.
         Copied from Ramot-systems-inc/.github (cli-kit/tests): change it there.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import pytest
import typer
from __cli__ import _kit
from __cli__._app import APP
from __cli__._kit import context, entry, options
from __cli__._kit.clicktree import is_group
from __cli__._kit.errors import (
    ApiError,
    CliError,
    ConfigError,
    LockedError,
    NotAuthenticatedError,
)
from __cli__.main import app
from typer.testing import CliRunner

DELETES = {"cancel", "clear", "delete", "remove", "reset", "revoke"}


def _commands(command, path=()):
    if is_group(command):
        for name, sub in command.commands.items():
            yield from _commands(sub, (*path, name))
    else:
        yield " ".join(path), command


COMMANDS = dict(_commands(typer.main.get_command(app)))


def _options(command) -> set[str]:
    return {spelling for param in command.params for spelling in param.opts}


def test_the_shared_code_was_not_edited_here():
    """Change it in Ramot-systems-inc/.github (cli-kit), then sync."""
    kit = Path(_kit.__file__).parent
    sums = (kit / "SHA256SUMS").read_text(encoding="utf-8")
    expected = dict(reversed(line.split()) for line in sums.splitlines())
    actual = {
        file.name: hashlib.sha256(
            file.read_text(encoding="utf-8").encode("utf-8")
        ).hexdigest()
        for file in kit.glob("*.py")
    }
    assert actual == expected


@pytest.mark.parametrize("name", [n for n in COMMANDS if n.split()[-1] == "list"])
def test_every_list_can_be_cut(name):
    spellings = _options(COMMANDS[name])
    # Pages from the server do the same job.
    assert {"--limit", "--offset"} <= spellings or {
        "--page",
        "--page-size",
    } <= spellings


@pytest.mark.parametrize("name", [n for n in COMMANDS if n.split()[-1] in DELETES])
def test_every_deletion_can_be_confirmed_up_front(name):
    assert {"--yes", "-y"} <= _options(COMMANDS[name])


@pytest.fixture
def quiet_state(monkeypatch):
    monkeypatch.setattr(context.state, "as_json", False)
    return context.state


def _confirm_app() -> typer.Typer:
    probe = typer.Typer()

    @probe.command()
    def drop(yes: bool = options.YES_OPTION) -> None:
        options.confirm("Drop it?", yes=yes)
        typer.echo("dropped")

    return probe


def test_yes_skips_the_question(quiet_state):
    assert "dropped" in CliRunner().invoke(_confirm_app(), ["-y"]).output


def test_the_question_can_be_answered(quiet_state):
    assert "dropped" in CliRunner().invoke(_confirm_app(), input="y\n").output
    refused = CliRunner().invoke(_confirm_app(), input="n\n")
    assert refused.exit_code == 1
    assert "dropped" not in refused.output


def test_nobody_to_answer_changes_nothing_and_names_the_flag(quiet_state):
    result = CliRunner().invoke(_confirm_app(), input="")
    assert result.exit_code == 2
    assert "--yes" in result.output
    assert "dropped" not in result.output


def test_json_never_asks(quiet_state, monkeypatch):
    monkeypatch.setattr(quiet_state, "as_json", True)
    result = CliRunner().invoke(_confirm_app(), input="y\n")
    assert result.exit_code == 2
    assert "dropped" not in result.output


FAILURES = [
    (ConfigError("no url"), 1, "error"),
    (NotAuthenticatedError(), 3, "not_authenticated"),
    (ApiError("Forbidden", "no", 403), 4, "forbidden"),
    (ApiError("Missing", "no", 404), 5, "not_found"),
    (ApiError("NetworkError", "refused"), 6, "unreachable"),
    (LockedError(), 7, "locked"),
    (ApiError("Boom", "broke", 500), 1, "error"),
]


def _run(monkeypatch, *argv: str, error: CliError | None = None) -> int:
    probe = entry.create_app("probe")

    @probe.command("fail")
    def fail() -> None:
        if error is not None:
            raise error

    monkeypatch.setattr(sys, "argv", [APP.name, *argv])
    with pytest.raises(SystemExit) as excinfo:
        entry.run(probe)
    return int(excinfo.value.code or 0)


@pytest.mark.parametrize(("error", "exit_code", "code"), FAILURES)
def test_a_failure_is_one_json_line_and_its_own_exit_code(
    monkeypatch, capsys, error, exit_code, code
):
    assert _run(monkeypatch, "fail", "--json", error=error) == exit_code

    out, err = capsys.readouterr()
    assert out == ""
    told = json.loads(err.strip().splitlines()[-1])["error"]
    assert set(told) == {"code", "message", "name", "status", "details"}
    assert told["code"] == code
    assert told["message"]


def test_a_failure_is_plain_text_without_json(monkeypatch, capsys):
    assert _run(monkeypatch, "fail", error=NotAuthenticatedError()) == 3
    assert f"{APP.name} login" in capsys.readouterr().err


def test_success_exits_zero(monkeypatch):
    assert _run(monkeypatch, "fail", "--json") == 0
    assert _run(monkeypatch, "fail") == 0


def test_a_mistyped_command_line_is_json_too(monkeypatch, capsys):
    assert _run(monkeypatch, "fail", "--nope", "--json") == 2
    told = json.loads(capsys.readouterr().err)["error"]
    assert told["code"] == "usage"
    assert "--nope" in told["message"]


def test_a_mistyped_command_line_without_json(monkeypatch, capsys):
    assert _run(monkeypatch, "fail", "--nope") == 2
    # Rich colours its output on GitHub Actions, inside the option's name too
    assert "--nope" in re.sub(r"\x1b\[[\d;]*m", "", capsys.readouterr().err)


def test_exit_status_of_a_command_survives_json(monkeypatch, tmp_path):
    for name in ("APPDATA", "XDG_CONFIG_HOME", "HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(tmp_path))
    for name in ("URL", "TOKEN", "INSECURE"):
        monkeypatch.delenv(f"{APP.env}_{name}", raising=False)
    monkeypatch.chdir(tmp_path)
    assert _run(monkeypatch, "status", "--json") == 3
