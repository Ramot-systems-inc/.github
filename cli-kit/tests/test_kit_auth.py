"""
Name: test_kit_auth.py
Purpose: The auth commands every Hive-org CLI shares (bluz, madash, peekaboo,
         dapi, pyhive): same names, same `auth status` keys, same exit codes, and a
         login a coding agent can run on its own.
         Copied from Ramot-systems-inc/.github (cli-kit/tests): change it there.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import json

import httpx
import pytest
from __cli__._app import APP
from __cli__._kit import auth
from __cli__._kit.config import Config, _load_file
from __cli__._kit.errors import EXIT_NOT_AUTHENTICATED, EXIT_UNREACHABLE
from __cli__.main import app
from typer.testing import CliRunner

ENV = APP.env
# Dapi tells more than next-auth does: whether the database password was given.
SESSION_ROUTE, SIGNED_IN, SIGNED_OUT = {
    "dapi": (
        "/api/session",
        {"signedIn": True, "dbVerified": True, "hasRole": True, "username": "dana"},
        {"signedIn": False, "dbVerified": False, "hasRole": False, "username": None},
    ),
}.get(
    APP.name,
    (
        "/api/auth/session",
        {"user": {"username": "dana"}, "expires": "2099-01-01T00:00:00Z"},
        {},
    ),
)
SHARED_KEYS = {
    "app",
    "url",
    "authenticated",
    "user",
    "method",
    "source",
    "expires",
    "detail",
}


@pytest.fixture
def cli(tmp_path, monkeypatch):
    """The CLI with its own config dir and no terminal, as an agent runs it."""
    for name in ("APPDATA", "XDG_CONFIG_HOME", "HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(tmp_path))
    for name in ("URL", "TOKEN", "INSECURE"):
        monkeypatch.delenv(f"{ENV}_{name}", raising=False)
    monkeypatch.chdir(tmp_path)

    def invoke(*args: str):
        return CliRunner().invoke(app, list(args))

    return invoke


@pytest.fixture
def browser(monkeypatch):
    """Stands in for the browser hand-off; `browser.token` is what it brings."""

    class Browser:
        def __init__(self) -> None:
            self.token: str | None = "new-token"
            self.calls: list[tuple[str, bool]] = []

    fake = Browser()

    def run(url: str, *, insecure: bool = False, wait: float = 0) -> str | None:
        fake.calls.append((url, insecure))
        return fake.token

    monkeypatch.setattr(auth, "_run_callback_server", run)
    return fake


@pytest.mark.parametrize(
    "command",
    [
        ["login"],
        ["logout"],
        ["whoami"],
        ["status"],
        ["auth", "login"],
        ["auth", "logout"],
        ["auth", "status"],
        ["auth", "whoami"],
        ["auth", "config"],
        ["plugin", "install"],
        ["plugin", "uninstall"],
        ["open"],
        ["health"],
        ["version"],
    ],
    ids=" ".join,
)
def test_shared_commands_exist(cli, command):
    assert cli(*command, "--help").exit_code == 0


def test_login_uses_the_saved_server_without_asking(cli, browser):
    Config(url="https://app.example.com", token="old", insecure=True).save()

    result = cli("login")

    assert result.exit_code == 0, result.output
    assert browser.calls == [("https://app.example.com", True)]
    assert _load_file()["token"] == "new-token"


def test_login_without_a_known_server_says_what_to_pass(cli, browser):
    result = cli("login")

    assert result.exit_code == 1
    assert "--url" in str(result.exception)
    assert browser.calls == []


def test_a_login_that_does_not_finish_fails_and_keeps_the_stored_one(cli, browser):
    Config(url="https://app.example.com", token="old").save()
    browser.token = None

    result = cli("login", "--url", "https://other.example.com")

    assert result.exit_code == 1
    assert _load_file()["token"] == "old"
    assert _load_file()["url"] == "https://app.example.com"


def test_login_json_prints_the_checked_status(cli, browser, stub_app):
    stub = stub_app()
    stub.route("GET", SESSION_ROUTE, SIGNED_IN)

    result = cli("--json", "login", "--url", stub.url)

    assert result.exit_code == 0, result.output
    status = json.loads(result.stdout)
    assert status["authenticated"] is True
    assert status["url"] == stub.url
    assert "new-token" not in result.output


def test_status_of_a_working_login(cli, stub_app):
    stub = stub_app()
    stub.route("GET", SESSION_ROUTE, SIGNED_IN)
    Config(url=stub.url, token="t").save()

    result = cli("--json", "auth", "status")

    assert result.exit_code == 0, result.output
    status = json.loads(result.stdout)
    assert SHARED_KEYS <= set(status)
    assert status["app"] == APP.name
    assert status["authenticated"] is True
    assert status["user"] == "dana"
    assert status["method"] == "session"
    assert status["source"] == "saved"
    assert status["detail"] is None


def test_status_of_an_expired_login(cli, stub_app):
    stub = stub_app()
    stub.route("GET", SESSION_ROUTE, SIGNED_OUT)
    Config(url=stub.url, token="t").save()

    result = cli("--json", "auth", "status")

    assert result.exit_code == EXIT_NOT_AUTHENTICATED
    status = json.loads(result.stdout)
    assert status["authenticated"] is False
    assert f"{APP.name} login" in status["detail"]


def test_status_without_a_login(cli):
    result = cli("--json", "auth", "status")

    assert result.exit_code == EXIT_NOT_AUTHENTICATED
    status = json.loads(result.stdout)
    assert SHARED_KEYS <= set(status)
    assert status["authenticated"] is False
    assert status["method"] is None
    assert status["source"] is None


def test_status_reports_an_unreachable_server(cli):
    Config(url="http://127.0.0.1:9", token="t").save()

    result = cli("--json", "auth", "status")

    assert result.exit_code == EXIT_UNREACHABLE
    status = json.loads(result.stdout)
    assert status["authenticated"] is False
    assert status["detail"]


def test_status_names_the_environment_as_the_source(cli, monkeypatch, stub_app):
    stub = stub_app()
    stub.route("GET", SESSION_ROUTE, SIGNED_IN)
    monkeypatch.setenv(f"{ENV}_URL", stub.url)
    monkeypatch.setenv(f"{ENV}_TOKEN", "from-env")

    result = cli("--json", "auth", "status")

    assert json.loads(result.stdout)["source"] == "env"


def test_logout_json(cli):
    Config(url="https://app.example.com", token="t").save()

    result = cli("--json", "logout")

    assert result.exit_code == 0
    assert json.loads(result.stdout) == {"logged_out": True}
    assert _load_file()["url"] == "https://app.example.com"
    assert _load_file()["token"] is None


def test_the_login_address_never_lands_on_stdout(monkeypatch, capsys):
    """stdout is for data: `login --json` must stay one JSON document."""
    monkeypatch.setattr(auth.webbrowser, "open", lambda url: False)

    assert auth._run_callback_server("https://app.example.com", wait=0.1) is None

    out, err = capsys.readouterr()
    assert out == ""
    assert "Opening browser to: https://app.example.com/cli-auth?" in err
    assert "No browser could be opened" in err


def test_a_code_that_cannot_be_redeemed_ends_the_wait(monkeypatch):
    import threading
    import time
    import urllib.request

    def open_page(url: str) -> bool:
        query = url.split("?", 1)[1]
        port = query.split("port=")[1].split("&")[0]
        code = query.split("code=")[1]
        target = f"http://127.0.0.1:{port}/callback?code={code}&handoff=x"

        def visit() -> None:
            try:
                urllib.request.urlopen(target, timeout=5).read()
            except OSError:
                pass

        threading.Thread(target=visit, daemon=True).start()
        return True

    def refuse(url: str, code: str, *, insecure: bool) -> str:
        raise auth.ApiError("Gone", "already used")

    monkeypatch.setattr(auth.webbrowser, "open", open_page)
    monkeypatch.setattr(auth, "_redeem_handoff_code", refuse)
    start = time.monotonic()

    assert auth._run_callback_server("https://app.example.com", wait=30) is None
    assert time.monotonic() - start < 10


def test_verification_code_is_not_reproducible_from_the_random_seed():
    import random

    random.seed(1)
    first = auth._verification_code()
    random.seed(1)
    assert auth._verification_code() != first


def test_an_access_token_is_sent_as_a_bearer(cli, monkeypatch):
    token = f"{APP.token_prefixes[0]}abc"
    current = {
        "user": {"username": "dana"},
        "expires": None,
        "accessToken": {"scope": "read-only", "expiresAt": None},
    }
    requests = []

    def answer(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        body = current if APP.name == "dapi" else {"status": 0, "data": current}
        return httpx.Response(200, json=body)

    real_client = httpx.Client
    monkeypatch.setattr(
        httpx,
        "Client",
        lambda **kw: real_client(**kw, transport=httpx.MockTransport(answer)),
    )
    Config(url="https://app.example.com", token=token).save()

    result = cli("--json", "status")

    assert result.exit_code == 0, result.output
    assert requests[0].url.path == "/api/access-tokens/current"
    assert requests[0].headers["authorization"] == f"Bearer {token}"
    assert "cookie" not in requests[0].headers
    status = json.loads(result.stdout)
    assert status["method"] == "access-token"
    assert status["user"] == "dana"
    assert token not in result.output
