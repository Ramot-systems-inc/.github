"""
Name: app.py
Purpose: What the shared code needs to know about the CLI it is part of. Each CLI
         fills one in, as `APP` in its own `_app.py`.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AppInfo:
    """One CLI's own names and texts."""

    # The command and Python package, e.g. "madash". Also its config folder.
    name: str
    # The app's name in messages, e.g. "Madash".
    title: str
    version: str
    # The HTTP client class, as "module:Class" (imported when first needed).
    client: str
    # Prefixes of the tokens a script can use instead of a browser login. They
    # travel as `Authorization: Bearer`; any other token is the session cookie.
    token_prefixes: tuple[str, ...]
    # Where to get such a token, for `login --help` and the docs.
    token_help: str
    # The page the browser ends on. Hebrew apps greet in Hebrew.
    hebrew: bool = True

    @property
    def env(self) -> str:
        """The prefix of this CLI's environment variables, e.g. "MADASH"."""
        return self.name.upper()
