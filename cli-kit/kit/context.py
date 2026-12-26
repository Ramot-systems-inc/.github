"""
Name: context.py
Purpose: The resolved global state (config + output mode), and clients built
         from it. Keeps command modules apart from the root app.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

from dataclasses import dataclass, field
from importlib import import_module
from typing import Any

from .._app import APP
from .config import Config, load_config


def client_class() -> Any:
    """The app's HTTP client class (`APP.client`)."""
    module, _, name = APP.client.partition(":")
    return getattr(import_module(module), name)


@dataclass
class AppState:
    """Process-wide CLI state, populated by the root Typer callback."""

    config: Config = field(default_factory=Config)
    as_json: bool = False
    quiet: bool = False
    # The values passed explicitly as global flags, kept apart from `config`
    # (which also folds in env vars and the config file). `login` needs the
    # distinction: an explicit `--url` must skip the prompt, a config-file url
    # must only be offered as the prompt's default.
    explicit_url: str | None = None
    explicit_token: str | None = None
    explicit_insecure: bool | None = None
    timeout: float | None = None

    def client(self) -> Any:
        """Build an authenticated client for the current configuration."""
        client = client_class()
        if self.timeout is not None:
            return client(self.config, timeout=self.timeout)
        return client(self.config)


# Single shared instance — the root callback fills it before any command runs.
state = AppState()


def configure(
    *,
    url: str | None,
    token: str | None,
    insecure: bool | None,
    as_json: bool,
    quiet: bool = False,
    timeout: float | None = None,
) -> None:
    """Resolve and store global configuration for the running command."""
    state.config = load_config(url=url, token=token, insecure=insecure)
    state.as_json = as_json
    state.quiet = quiet
    state.explicit_url = url
    state.explicit_token = token
    state.explicit_insecure = insecure
    state.timeout = timeout
