"""
Name: entry.py
Purpose: The root of every Hive-org CLI: the global options, the commands all of
         them have, and `run`, which turns every failure into one message and the
         exit code that names it.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import sys
from typing import Any, NoReturn

# Windows defaults stdout/stderr to the legacy console codepage (cp1252), which
# cannot encode Hebrew text or Rich's Unicode glyphs (checkmarks, etc.) whenever
# output isn't a real attached console: piped, redirected, or run from a script
# or agent. Force UTF-8 here, before any Rich Console is constructed (importing
# output.py below does that).
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except (ValueError, OSError):
            pass

import typer

from .._app import APP
from . import auth
from .clicktree import is_group, takes_a_value
from .context import configure, state
from .errors import EXIT_ERROR, EXIT_USAGE, CliError
from .interactive import interactive
from .output import fail, report, warn


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"{APP.name} {APP.version}")
        raise typer.Exit()


def _root(
    url: str | None = typer.Option(
        None,
        "--url",
        help=f"{APP.title} base URL (overrides config/env).",
        rich_help_panel="Global",
    ),
    token: str | None = typer.Option(
        None,
        "--token",
        help="Token (overrides config/env). Visible in process listings: "
        f"prefer {APP.env}_TOKEN.",
        rich_help_panel="Global",
    ),
    insecure: bool | None = typer.Option(
        None,
        "--insecure/--secure",
        help="Toggle TLS verification.",
        rich_help_panel="Global",
    ),
    json_output: bool = typer.Option(
        False,
        "--json",
        help="Emit raw JSON instead of tables, errors included.",
        rich_help_panel="Global",
    ),
    quiet: bool = typer.Option(
        False,
        "--quiet",
        "-q",
        help="Suppress success/warning chatter: only data and errors. "
        "For scripting/agents.",
        rich_help_panel="Global",
    ),
    timeout: float | None = typer.Option(
        None,
        "--timeout",
        help="HTTP request timeout in seconds (default 30).",
        rich_help_panel="Global",
    ),
    _version: bool | None = typer.Option(
        None,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show version and exit.",
    ),
) -> None:
    """Resolve global configuration before any command runs."""
    configure(
        url=url,
        token=token,
        insecure=insecure,
        as_json=json_output,
        quiet=quiet,
        timeout=timeout,
    )
    if token:
        warn(
            "--token is visible in process listings. Use the "
            f"{APP.env}_TOKEN environment variable instead."
        )


def _version_command() -> None:
    """Print the CLI version."""
    typer.echo(f"{APP.name} {APP.version}")


def create_app(description: str) -> typer.Typer:
    """The root Typer app, with the commands every CLI has."""
    app = typer.Typer(help=description, no_args_is_help=True, add_completion=True)
    app.callback()(_root)
    app.add_typer(auth.app, name="auth")
    app.command("login")(auth.login)
    app.command("logout")(auth.logout)
    app.command("whoami")(auth.whoami)
    app.command("status")(auth.status)
    app.command("version")(_version_command)
    app.command("interactive")(interactive)
    return app


# Global flags Click only recognises before the subcommand. Recognised here so
# `<app> things list --json` works the same as `<app> --json things list`:
# flags shouldn't care where you put them when chaining.
_GLOBAL_FLAGS = {"--json", "--quiet", "-q", "--insecure", "--secure"}
_GLOBAL_OPTS_WITH_VALUE = {"--url", "--token", "--timeout"}


def value_taking_options(app: typer.Typer) -> set[str]:
    """
    Every `--flag` / `-x` spelling, across the whole command tree, whose Click
    option consumes a following value (i.e. is not a boolean flag).

    Built by introspecting the real Click command tree (through `clicktree`,
    since Typer vendors its own Click and `isinstance` against the `click`
    package answers False) instead of guessing from argv shape: a guess ("any
    unrecognised `-x` might take a value") can't tell a boolean like
    `--with-parents` from a value option like `--value`, and wrongly swallowing
    the token after a boolean flag is what broke `--with-parents --json`.
    """
    opts = set(_GLOBAL_OPTS_WITH_VALUE)

    def walk(command: Any) -> None:
        for param in command.params:
            if takes_a_value(param):
                opts.update(param.opts)
        if is_group(command):
            for sub in command.commands.values():
                walk(sub)

    walk(typer.main.get_command(app))
    return opts


def reorder_global_flags(app: typer.Typer, argv: list[str]) -> list[str]:
    """
    Move recognised global flags to the front so they work in any position.

    A token only counts as a flag when it is in flag position. The value of
    some other option can spell one exactly (`--name --json`), and hoisting it
    would both enable a global the user never asked for and leave the option it
    belonged to holding the next token instead. So a token preceded by a
    known value-taking option is treated as that option's value and left
    alone; a token preceded by a boolean flag (known or not) is not.
    """
    takes_value = value_taking_options(app)
    front: list[str] = []
    rest: list[str] = []
    previous_takes_value = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        # Everything after a bare `--` is positional data by convention.
        if arg == "--":
            rest.extend(argv[i:])
            break

        is_value = previous_takes_value
        if not is_value and (
            arg in _GLOBAL_FLAGS
            or ("=" in arg and arg.split("=", 1)[0] in _GLOBAL_OPTS_WITH_VALUE)
        ):
            # `--timeout=5` carries its own value, like the spaced form below.
            front.append(arg)
        elif not is_value and arg in _GLOBAL_OPTS_WITH_VALUE and i + 1 < len(argv):
            front.extend([arg, argv[i + 1]])
            i += 2
            previous_takes_value = False
            continue
        else:
            rest.append(arg)

        # `--xyz=value` carries its own value and a bare `--` was handled
        # above; otherwise only a *known* value-taking option consumes the
        # next token: a boolean flag (recognised or not) never does.
        previous_takes_value = not is_value and "=" not in arg and arg in takes_value
        i += 1
    return front + rest


def _fail_as_json(error: Exception) -> NoReturn:
    """A mistake in the command line itself, in the shape of every other error."""
    describe = getattr(error, "format_message", None)
    if not callable(describe):
        raise error
    state.as_json = True
    exit_code = int(getattr(error, "exit_code", EXIT_USAGE))
    report(CliError(describe(), exit_code=exit_code))
    sys.exit(exit_code)


def run(app: typer.Typer) -> None:
    """Console-script entry point. Exit codes: see errors.py."""
    argv = reorder_global_flags(app, sys.argv[1:])
    sys.argv = [sys.argv[0], *argv]
    # Under --json Click must not print its own usage text.
    as_json = "--json" in argv[: _leading_globals(argv)]
    try:
        result = app(standalone_mode=not as_json)
    except CliError as exc:
        report(exc)
        sys.exit(exc.exit_code)
    except KeyboardInterrupt:
        # A raw traceback on Ctrl-C is noise, not information: exit with
        # the conventional SIGINT status instead.
        typer.echo(err=True)
        fail("Interrupted.")
        sys.exit(130)
    except typer.Abort:
        report(CliError("Aborted."))
        sys.exit(EXIT_ERROR)
    except Exception as exc:
        if not as_json:
            raise
        _fail_as_json(exc)
    # Without Click's standalone mode an `Exit` comes back as a value.
    sys.exit(result if isinstance(result, int) else 0)


def _leading_globals(argv: list[str]) -> int:
    """How many of the reordered arguments are global flags."""
    count = 0
    while count < len(argv):
        name = argv[count].split("=", 1)[0]
        if argv[count] in _GLOBAL_FLAGS or "=" in argv[count]:
            count += 1
        elif name in _GLOBAL_OPTS_WITH_VALUE:
            count += 2
        else:
            break
    return count
