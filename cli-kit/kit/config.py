"""
Name: config.py
Purpose: Load, save and resolve the configuration (server URL + token).
         In order: command-line flags, environment, config file.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import typer
from dotenv import load_dotenv

from .._app import APP
from .errors import ConfigError

# The apps authenticate browser requests with a next-auth session cookie. Over HTTPS
# next-auth uses the "__Secure-" prefixed cookie; over plain HTTP it does not.
SECURE_COOKIE_NAME = "__Secure-next-auth.session-token"
INSECURE_COOKIE_NAME = "next-auth.session-token"

ENV_URL = f"{APP.env}_URL"
ENV_TOKEN = f"{APP.env}_TOKEN"
ENV_INSECURE = f"{APP.env}_INSECURE"

_CONFIG_FILE_NAME = "config.json"


def _config_dir() -> Path:
    """Cross-platform per-user config directory for the CLI."""
    return Path(typer.get_app_dir(APP.name))


def _config_path() -> Path:
    return _config_dir() / _CONFIG_FILE_NAME


def _as_bool(value: str | bool | None) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass
class Config:
    """Resolved CLI configuration."""

    url: str | None = None
    token: str | None = None
    insecure: bool = False

    @property
    def is_access_token(self) -> bool:
        """True when `token` is a personal access token, not a session token."""
        return bool(self.token and self.token.startswith(APP.token_prefixes))

    @property
    def method(self) -> str | None:
        """How `token` signs in: "access-token", "session", or None without one."""
        if not self.token:
            return None
        return "access-token" if self.is_access_token else "session"

    @property
    def auth_headers(self) -> dict[str, str]:
        """The header that carries an access token; a session goes in `cookies`."""
        if self.is_access_token:
            return {"Authorization": f"Bearer {self.token}"}
        return {}

    @property
    def cookies(self) -> dict[str, str]:
        """next-auth's session cookie, the credential the browser sends."""
        if self.token and not self.is_access_token:
            return {self.cookie_name: self.token}
        return {}

    @property
    def cookie_name(self) -> str:
        """Pick the next-auth cookie name that matches the server scheme."""
        url = (self.url or "").lower()
        return INSECURE_COOKIE_NAME if url.startswith("http://") else SECURE_COOKIE_NAME

    def require_url(self) -> str:
        """The server URL without a trailing slash; raises ConfigError when unset."""
        if not self.url:
            raise ConfigError(
                f"No {APP.title} server URL configured. Run `{APP.name} login`, "
                f"or pass --url / set {ENV_URL}."
            )
        return self.url.rstrip("/")

    def save(self) -> Path:
        """Persist config to disk, creating the directory if needed."""
        path = _config_path()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(asdict(self), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        # Tokens are sensitive: tighten permissions where the OS supports it.
        try:
            path.chmod(0o600)
        except OSError:
            pass
        return path


def _load_file() -> dict[str, Any]:
    path = _config_path()
    if not path.exists():
        return {}
    try:
        data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        return data
    except (json.JSONDecodeError, OSError) as exc:
        raise ConfigError(f"Could not read config file {path}: {exc}") from exc


def load_config(
    *,
    url: str | None = None,
    token: str | None = None,
    insecure: bool | None = None,
) -> Config:
    """
    Build the effective configuration. Precedence: explicit args > env > file.

    A local .env (in the current folder) is loaded first, so the variables in
    it count as environment.
    """
    load_dotenv(override=False)
    file_data = _load_file()

    resolved_url = url or os.getenv(ENV_URL) or file_data.get("url")
    resolved_token = token or os.getenv(ENV_TOKEN) or file_data.get("token")

    if insecure is not None:
        resolved_insecure = insecure
    elif os.getenv(ENV_INSECURE) is not None:
        resolved_insecure = _as_bool(os.getenv(ENV_INSECURE))
    else:
        resolved_insecure = bool(file_data.get("insecure", False))

    return Config(
        url=resolved_url,
        token=resolved_token,
        insecure=resolved_insecure,
    )


def config_location() -> Path:
    """Public accessor for the config file path (used by `auth config`)."""
    return _config_path()
