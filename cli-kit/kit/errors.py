"""
Name: errors.py
Purpose: The errors a CLI raises, the exit code of each and its JSON form. The
         same in every Hive-org CLI, so a script can tell "sign in" from "you may
         not" from "no such thing" without reading the message.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

from typing import Any

from .._app import APP

EXIT_ERROR = 1
EXIT_USAGE = 2
EXIT_NOT_AUTHENTICATED = 3
EXIT_FORBIDDEN = 4
EXIT_NOT_FOUND = 5
EXIT_UNREACHABLE = 6
EXIT_LOCKED = 7

# The word for each exit code in `--json` errors (`error.code`).
CODES = {
    EXIT_ERROR: "error",
    EXIT_USAGE: "usage",
    EXIT_NOT_AUTHENTICATED: "not_authenticated",
    EXIT_FORBIDDEN: "forbidden",
    EXIT_NOT_FOUND: "not_found",
    EXIT_UNREACHABLE: "unreachable",
    EXIT_LOCKED: "locked",
}

_UNREACHABLE_NAMES = {"NetworkError", "network_error"}
_FORBIDDEN_NAMES = {"ForbiddenError", "forbidden"}


class CliError(Exception):
    """Base class for every error the CLI raises."""

    exit_code = EXIT_ERROR

    def __init__(self, *args: object, exit_code: int | None = None) -> None:
        super().__init__(*args)
        if exit_code is not None:
            self.exit_code = exit_code

    def payload(self) -> dict[str, Any]:
        """The `error` object that `--json` prints."""
        return {
            "code": CODES.get(self.exit_code, "error"),
            "message": str(self),
            "name": None,
            "status": None,
            "details": None,
        }


class ConfigError(CliError):
    """Raised when configuration is missing or invalid (e.g. no server URL)."""


class NotAuthenticatedError(CliError):
    """Raised when the server demands a login the client cannot satisfy."""

    exit_code = EXIT_NOT_AUTHENTICATED

    def __init__(self, message: str | None = None) -> None:
        super().__init__(
            message
            or f"Not logged in (or the login expired). Run `{APP.name} login` first."
        )


class LockedError(CliError):
    """The server's encrypted store waits for the database password."""

    exit_code = EXIT_LOCKED

    def __init__(self, message: str | None = None) -> None:
        super().__init__(
            message
            or f"{APP.title} needs the database password. Run `{APP.name} db unlock`, "
            "or enter it in the web app."
        )


class ApiError(CliError):
    """
    Raised when the server answers with an error, or cannot be reached.

    Attributes:
        error_name: The server's own name or code for the error.
        error_message: Human-readable message (often Hebrew).
        http_status: HTTP status code, when there was a response.
        details: What else the server said, e.g. the fields it refused.
    """

    def __init__(
        self,
        name: str,
        message: str,
        http_status: int | None = None,
        details: Any = None,
    ) -> None:
        self.error_name = name
        self.error_message = message
        self.http_status = http_status
        self.details = details
        text = f"{name}: {message}" if message else name
        if http_status is not None:
            text = f"{text} (HTTP {http_status})"
        if isinstance(details, list):
            for item in details:
                if isinstance(item, dict):
                    where = item.get("path") or "(body)"
                    text += f"\n  {where}: {item.get('message')}"
        super().__init__(text, exit_code=_exit_code(name, http_status))

    def payload(self) -> dict[str, Any]:
        return super().payload() | {
            "message": self.error_message or self.error_name,
            "name": self.error_name,
            "status": self.http_status,
            "details": self.details,
        }


def _exit_code(name: str, http_status: int | None) -> int:
    if name in _UNREACHABLE_NAMES:
        return EXIT_UNREACHABLE
    if name in _FORBIDDEN_NAMES or http_status == 403:
        return EXIT_FORBIDDEN
    if http_status == 404 or name == "not_found":
        return EXIT_NOT_FOUND
    if http_status == 401:
        return EXIT_NOT_AUTHENTICATED
    if http_status == 423:
        return EXIT_LOCKED
    return EXIT_ERROR
