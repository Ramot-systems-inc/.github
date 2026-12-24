"""
Name: auth.py
Purpose: `login`, `logout`, `whoami`, `status` and `auth config`, the same in every
         Hive-org CLI. Stores the server address and what signs the other commands
         in: a browser session, or a token for scripts and CI.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import os
import secrets
import socket
import string
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

import httpx
import tqdm  # type: ignore[import-untyped, unused-ignore]
import typer
from InquirerPy.prompts.confirm import ConfirmPrompt
from InquirerPy.prompts.input import InputPrompt
from InquirerPy.prompts.secret import SecretPrompt

from .._app import APP
from .config import (
    ENV_TOKEN,
    Config,
    _load_file,
    config_location,
    load_config,
)
from .context import client_class, state
from .errors import (
    EXIT_NOT_AUTHENTICATED,
    ApiError,
    CliError,
    ConfigError,
    NotAuthenticatedError,
)
from .options import show
from .output import success, warn

app = typer.Typer(help="Authentication and CLI configuration.", no_args_is_help=True)

# How long the callback server keeps listening after the login has succeeded,
# so a browser navigation that repeats the handoff code still lands on the
# success page rather than a connection error.
#
# Sized for a human, not a round trip: popup blockers mean the browser cannot
# hand off on its own, so the user has to notice the "השלם התחברות" button and
# click it. The wait costs the user nothing -- it runs on a daemon thread while
# `login` gets on with its remaining prompts (see `_run_callback_server`) -- so
# it is set generously rather than trimmed.
POST_SUCCESS_GRACE_SECONDS = 30.0

# How long `login` waits for the browser (`--wait`). Enough for a page that
# still has to go through the Hive login, and under the two minutes after which
# coding agents kill a command by default.
LOGIN_WAIT_SECONDS = 100.0


class AuthHTTPServer(ThreadingHTTPServer):
    """
    Callback HTTP server for the CLI login handshake.

    Threading matters here: Chrome routinely opens speculative pre-connect
    sockets that send no bytes. A single-threaded server blocks inside the
    handler reading from such a socket and never accepts the real callback
    connection, which is what made `login` sit out the full 60s timeout
    even after the browser reported success.
    """

    daemon_threads = True

    # The port scan below means "give me a port nobody is serving on", and
    # SO_REUSEADDR breaks exactly that: a second `login` started while a
    # previous server is still in its post-success grace window binds the same
    # port successfully, and the two then race for the browser's callback. With
    # reuse off, an occupied port raises OSError and the scan moves on.
    allow_reuse_address = False

    def server_bind(self) -> None:
        """Claim the port exclusively before binding.

        Clearing `allow_reuse_address` is not enough on Windows: without
        SO_EXCLUSIVEADDRUSE a second bind to a port another socket is already
        listening on can still succeed, and the two servers then split the
        incoming callbacks between them at random -- which is precisely the
        ambiguity the port scan exists to avoid.
        """
        exclusive = getattr(socket, "SO_EXCLUSIVEADDRUSE", None)
        if exclusive is not None:
            self.socket.setsockopt(socket.SOL_SOCKET, exclusive, 1)
        super().server_bind()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.token: str | None = None
        self.token_received = threading.Event()
        # Set when the browser delivered a code that could not be redeemed: the
        # code is spent, so nothing more will come and waiting on is pointless.
        self.redeem_failed = threading.Event()
        # Handoff codes already exchanged for a token, so a repeat callback
        # carrying the same code is answered from here instead of re-redeeming
        # it. Handoff codes are strictly single-use server-side, so
        # without this the second delivery of the *same* login always fails.
        self.redeemed: dict[str, str] = {}
        self.redeemed_lock = threading.Lock()


_RESULT_PAGE = """<!doctype html>
<html dir="{direction}" lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  body {{
    margin: 0; min-height: 100vh; display: flex; align-items: center;
    justify-content: center; background: #0f1115; color: #e6e6e6;
    font-family: Segoe UI, system-ui, -apple-system, sans-serif;
  }}
  .card {{
    max-width: 26rem; padding: 2.5rem; border-radius: 1rem; text-align: center;
    background: #171a21; border: 1px solid rgba(255,255,255,.08);
  }}
  .mark {{ font-size: 3rem; line-height: 1; color: {color}; }}
  h1 {{ font-size: 1.25rem; margin: 1rem 0 .5rem; }}
  p {{ margin: 0; color: #9aa3b2; font-size: .95rem; }}
</style>
</head>
<body>
  <div class="card">
    <div class="mark">{mark}</div>
    <h1>{heading}</h1>
    <p>{detail}</p>
  </div>
</body>
</html>
"""


_HEBREW_PAGE = {
    True: (
        "ההתחברות הושלמה",
        "ההתחברות הושלמה בהצלחה",
        "ניתן לסגור לשונית זו ולחזור למסוף.",
    ),
    False: (
        "ההתחברות נכשלה",
        "לא התקבל קוד התחברות",
        "חזור למסוף והדבק את הקוד באופן ידני.",
    ),
}
_ENGLISH_PAGE = {
    True: (
        "Logged in",
        "You're logged in",
        "You can close this tab and return to the terminal.",
    ),
    False: (
        "Login failed",
        "No handoff code received",
        "Return to the terminal and paste the code manually.",
    ),
}


def _result_page(*, ok: bool) -> bytes:
    """The page a browser *navigation* to the callback lands on.

    The widget's fetch() gets JSON and the user never leaves the app's tab. When
    that fetch is blocked -- Chrome's Local Network Access check can refuse an
    HTTPS page reaching 127.0.0.1 regardless of what this server sends back --
    the page falls back to opening the callback URL directly, and the user ends
    up looking at this.
    """
    title, heading, detail = (_HEBREW_PAGE if APP.hebrew else _ENGLISH_PAGE)[ok]
    return _RESULT_PAGE.format(
        direction="rtl" if APP.hebrew else "ltr",
        lang="he" if APP.hebrew else "en",
        title=title,
        color="#4ade80" if ok else "#f87171",
        mark="&check;" if ok else "&times;",
        heading=heading,
        detail=detail,
    ).encode("utf-8")


def _redeem_handoff_code(url: str, handoff_code: str, *, insecure: bool) -> str:
    """
    Exchange a single-use CLI login handoff code for the session token it was
    minted for, over HTTPS -- POST /api/cli-auth/redeem.

    The browser never hands this process the raw session token: only this
    opaque, short-TTL code, which the server deletes on first redemption.
    Raises `ApiError` on an unknown/already-used/expired code or a
    network failure.
    """
    with httpx.Client(
        base_url=url.rstrip("/"), verify=not insecure, timeout=10.0
    ) as http:
        try:
            response = http.post("/api/cli-auth/redeem", json={"code": handoff_code})
        except httpx.RequestError as exc:
            raise ApiError("NetworkError", str(exc)) from exc
    data = client_class().unwrap(response)
    token = data.get("token") if isinstance(data, dict) else None
    if not token:
        raise ApiError("InvalidResponse", "Redeem response carried no token.")
    return str(token)


def _shutdown_server(server: AuthHTTPServer, serve_thread: threading.Thread) -> None:
    """Stop the callback server and release its socket."""
    server.shutdown()
    serve_thread.join(timeout=5)
    server.server_close()


def _shutdown_after_grace(
    server: AuthHTTPServer, serve_thread: threading.Thread
) -> None:
    """Keep answering the callback for the grace window, then shut down.

    Runs on a daemon thread so a login that has already produced its token does
    not make the user wait for the window to expire.
    """
    time.sleep(POST_SUCCESS_GRACE_SECONDS)
    _shutdown_server(server, serve_thread)


def _verification_code() -> str:
    """The `XXXX-XXXX` code that ties the browser callback to this login.

    Drawn from `secrets`: it is the only thing stopping another local process
    from feeding this server a token, so it must not be guessable from
    the seeded `random` module.
    """
    chars = string.ascii_uppercase + string.digits
    part1 = "".join(secrets.choice(chars) for _ in range(4))
    part2 = "".join(secrets.choice(chars) for _ in range(4))
    return f"{part1}-{part2}"


def _redeem_failure(exc: ApiError) -> str:
    message = f"Could not redeem handoff code: {exc}"
    if "CERTIFICATE_VERIFY_FAILED" in message:
        message += " (self-signed certificate? log in again with --insecure)"
    return message


def _run_callback_server(
    url: str, *, insecure: bool = False, wait: float = LOGIN_WAIT_SECONDS
) -> str | None:
    """
    Run a temporary local HTTP server to receive the CLI login handoff code
    and redeem it for the session token.

    Generates a verification code, opens the browser, and returns the token on success.
    """
    code = _verification_code()
    allowed_origin = (
        f"{urllib.parse.urlparse(url).scheme}://{urllib.parse.urlparse(url).netloc}"
    )

    class CallbackHandler(BaseHTTPRequestHandler):
        # Bound the read on an idle connection so a stray socket cannot hold a
        # worker thread (and the login) open indefinitely.
        timeout = 5

        def log_message(self, format: str, *args: Any) -> None:
            # Suppress normal HTTP request logging
            pass

        def _send_cors_headers(self) -> None:
            # Scoped to the origin the user is logging into -- a wildcard
            # here would let any local page (or process able to reach
            # 127.0.0.1) read the callback response.
            self.send_header("Access-Control-Allow-Origin", allowed_origin)
            self.send_header("Vary", "Origin")
            self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "*")
            # Legacy Private Network Access opt-in. Chrome has replaced the
            # header-based opt-in with a permission-gated Local Network Access
            # check, so a fetch() from the HTTPS page can fail no matter what
            # we send back -- which is why the page also offers a plain
            # navigation to this server (see _wants_html below). Kept because
            # it still satisfies browsers on the older behaviour.
            self.send_header("Access-Control-Allow-Private-Network", "true")
            self.send_header("Access-Control-Max-Age", "600")

        def _wants_html(self) -> bool:
            """True when this is a browser navigation rather than a fetch().

            A navigation sends `Accept: text/html,...`; fetch() defaults to
            `*/*`. Navigations are not subject to CORS or Local Network Access,
            so they are the path that always works -- but they land the user on
            this server's response, so it has to be a real page.
            """
            return "text/html" in self.headers.get("Accept", "")

        def _respond(self, status: int, *, json_body: bytes, html_body: bytes) -> None:
            html = self._wants_html()
            self.send_response(status)
            self._send_cors_headers()
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
                if html
                else "application/json; charset=utf-8",
            )
            body = html_body if html else json_body
            self.send_header("Content-Length", str(len(body)))
            try:
                self.end_headers()
                self.wfile.write(body)
            except OSError:
                # The page's fetch() aborts on its own timeout, which closes
                # this socket mid-response. The login itself is already decided
                # by the time we get here, so a dead socket is not a failure --
                # swallowing it keeps the handler from unwinding past the code
                # that reports the result.
                pass

        def do_OPTIONS(self) -> None:
            self.send_response(204)
            self._send_cors_headers()
            self.end_headers()

        def do_GET(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            params = urllib.parse.parse_qs(parsed.query)

            # The verification code must match the one this process generated
            # and printed/embedded in the login URL. Without this check any
            # local process able to reach 127.0.0.1:<port> during the login
            # window could POST its own token and have it silently accepted
            # .
            code_list = params.get("code")
            if not code_list or code_list[0] != code:
                self._respond(
                    403,
                    json_body=b'{"status":"error","error":"code_mismatch"}',
                    html_body=_result_page(ok=False),
                )
                return

            handoff_list = params.get("handoff")
            if not handoff_list or not handoff_list[0]:
                self._respond(
                    400,
                    json_body=b'{"status":"error","error":"no_handoff_code"}',
                    html_body=_result_page(ok=False),
                )
                return

            handoff_code = handoff_list[0]
            server: AuthHTTPServer = self.server  # type: ignore[assignment]

            # The same handoff code routinely arrives twice: the page's fetch()
            # is aborted (its own 3s timeout, or Chrome's Local Network Access
            # check killing the response) *after* this server already redeemed
            # it, and the page then falls back to a plain navigation carrying
            # that same code. Redeeming is single-use server-side, so the
            # second delivery used to fail and land the user on "לא התקבל קוד
            # התחברות" even though the login had in fact succeeded.
            # Replaying the first result makes the callback idempotent.
            # The lock is held across the whole check-redeem-store, not just
            # around the dict: the two deliveries of one code routinely overlap,
            # and a lock that only guards the lookup lets both threads miss the
            # cache, both call out, and the loser get "already-used" back --
            # exactly the failure this cache exists to prevent. Serializing
            # costs nothing here; a login produces a couple of requests, not
            # concurrent traffic.
            with server.redeemed_lock:
                token = server.redeemed.get(handoff_code)
                if token is None:
                    # Redeem the handoff code for the real session token over
                    # HTTPS. The browser never sent us the token itself.
                    try:
                        token = _redeem_handoff_code(
                            url, handoff_code, insecure=insecure
                        )
                    except ApiError as exc:
                        warn(_redeem_failure(exc))
                        self._respond(
                            400,
                            json_body=b'{"status":"error","error":"redeem_failed"}',
                            html_body=_result_page(ok=False),
                        )
                        server.redeem_failed.set()
                        return
                    server.redeemed[handoff_code] = token

            # Record the result *before* answering: writing the response can
            # fail on a socket the browser already abandoned, and the login
            # must not be lost to that.
            server.token = token
            server.token_received.set()
            self._respond(
                200,
                json_body=b'{"status":"success"}',
                html_body=_result_page(ok=True),
            )

    server = None
    for p in range(52400, 52411):
        try:
            server = AuthHTTPServer(("127.0.0.1", p), CallbackHandler)
            port = p
            break
        except OSError:
            continue
    if server is None:
        try:
            server = AuthHTTPServer(("127.0.0.1", 0), CallbackHandler)
            port = server.server_address[1]
        except OSError as exc:
            warn(f"Could not start local server for auto-login: {exc}")
            return None
    login_url = f"{url.rstrip('/')}/cli-auth?port={port}&code={code}"

    # On stderr: stdout carries only data, so `login --json` stays parseable.
    typer.echo("\n==================================================", err=True)
    typer.echo(f"  Authentication Code: {code}", err=True)
    typer.echo("==================================================", err=True)
    typer.echo(f"Opening browser to: {login_url}\n", err=True)

    if webbrowser.open(login_url) is False:
        warn("No browser could be opened here. Open the address above in one.")

    start_time = time.time()
    last_elapsed = 0.0

    serve_thread = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.1}
    )
    serve_thread.daemon = True
    serve_thread.start()

    try:
        with tqdm.tqdm(
            total=round(wait),
            disable=not sys.stderr.isatty(),
            desc="Waiting for authentication",
            unit="s",
            bar_format="{desc}: |{bar}| {n:.0f}/{total_fmt}s",
        ) as pbar:
            # Wait in short slices so the bar keeps moving, but return the
            # instant the callback lands instead of running out the clock.
            while not (server.token_received.is_set() or server.redeem_failed.is_set()):
                elapsed = time.time() - start_time
                if elapsed >= wait:
                    break
                server.token_received.wait(min(0.2, wait - elapsed))
                elapsed = time.time() - start_time
                if elapsed - last_elapsed >= 1.0:
                    pbar.update(int(elapsed - last_elapsed))
                    last_elapsed = elapsed
    finally:
        # Keep serving for a while after succeeding. The page may still be
        # about to deliver the same handoff code by navigation -- its fetch()
        # having been aborted or blocked, leaving the user to click "השלם
        # התחברות" -- and with the server already gone that navigation lands on
        # a connection error instead of the success page. The callback is
        # idempotent, so the late arrival costs nothing.
        #
        # Torn down from a daemon thread rather than by sleeping here: blocking
        # the caller would add the full grace period to every successful login,
        # and the user has prompts left to answer. Both threads are daemons, so
        # whichever way `login` ends they never hold the process open.
        if server.token_received.is_set():
            threading.Thread(
                target=_shutdown_after_grace,
                args=(server, serve_thread),
                daemon=True,
            ).start()
        else:
            _shutdown_server(server, serve_thread)

    return server.token


# Public names for the browser handoff, for an SDK's own login.
browser_login = _run_callback_server
redeem_handoff_code = _redeem_handoff_code


def _interactive() -> bool:
    """Whether someone is there to answer a prompt."""
    return sys.stdin.isatty() and not state.as_json


@app.command()
def login(
    url: str | None = typer.Option(
        None,
        "--url",
        help=f"{APP.title} base URL, e.g. https://{APP.name}.example.com.",
    ),
    token: str | None = typer.Option(
        None,
        "--token",
        help=f"Sign in with a token instead of the browser: {APP.token_help}",
    ),
    insecure: bool | None = typer.Option(
        None, "--insecure/--secure", help="Skip TLS verification (self-signed certs)."
    ),
    wait: float = typer.Option(
        LOGIN_WAIT_SECONDS, "--wait", help="Seconds to wait for the browser."
    ),
) -> None:
    """
    Log in through the browser and store the session.

    A browser that is already signed in finishes on its own. Without a terminal
    (scripts, coding agents) or with --json nothing is ever asked: the server
    is --url, else the saved one, and a login that does not finish fails and
    leaves the stored one alone.

    In the browser tab it opens, either let it hand off
    automatically or copy the handoff code it shows and paste it here -- the
    CLI exchanges it for the real session token itself.

    Scripts and CI don't log in: they set the app's _TOKEN variable to a token
    instead. `--token` takes one too, but shows it in process listings.
    """
    existing = load_config()

    # `<app> --url X login` binds --url/--token/--insecure to the *root*
    # callback (they are reordered to the front of argv so they work in any
    # position), leaving this command's own options None. Fall back to what the
    # root actually resolved so the flags are not silently dropped here.
    url = url or state.explicit_url
    token = token or state.explicit_token
    if insecure is None:
        insecure = state.explicit_insecure

    # Prompts are for a person at a terminal; anyone else gets the saved values.
    interactive = _interactive()

    if not url:
        url = existing.url
        if interactive:
            url = InputPrompt(
                message=f"{APP.title} server URL:",
                default=existing.url or "https://",
            ).execute()
    if not url:
        raise ConfigError(
            f"No {APP.title} server URL is saved. "
            f"Pass it: `{APP.name} login --url https://…`."
        )

    # Settled before the browser flow: redeeming the handoff code is itself an
    # HTTPS call, and asking only afterwards verified a self-signed cert anyway
    # and failed every automatic login against such a server.
    if insecure is None:
        insecure = existing.insecure
        if interactive:
            insecure = ConfirmPrompt(
                message="Skip TLS verification (self-signed cert)?",
                default=existing.insecure,
            ).execute()

    if not token:
        # Try automatic login first
        try:
            token = _run_callback_server(url, insecure=insecure, wait=wait)
            if token:
                success("Successfully authenticated automatically!")
        # Deliberately broad: whatever stops the browser flow (a busy port, no
        # browser, a failed redeem), the answer is the manual prompt below.
        except Exception as exc:  # noqa: BLE001
            warn(f"Automatic login failed: {exc}")

        # Fallback to manual entry if automatic login did not obtain a token.
        # What's pasted here is the handoff code shown in the browser tab,
        # not the raw session token -- it still has to be redeemed.
        if not token and interactive:
            handoff_code = SecretPrompt(
                message="Handoff code (leave blank to cancel):",
            ).execute()
            if handoff_code:
                try:
                    token = _redeem_handoff_code(url, handoff_code, insecure=insecure)
                except ApiError as exc:
                    warn(_redeem_failure(exc))
        if not token:
            raise CliError(
                "Login did not finish, so nothing was saved. The browser has to be "
                "signed in to Hive; finish on the page it opened, or run "
                f"`{APP.name} login` again (--wait gives it longer)."
            )

    config = Config(url=url.rstrip("/"), token=token, insecure=insecure)
    path = config.save()
    success(f"Saved configuration to {path}")
    if os.getenv(ENV_TOKEN):
        warn(f"{ENV_TOKEN} is set and takes priority over the login just saved.")
    if state.as_json:
        # What later commands will use, checked against the server.
        state.explicit_token = None
        state.config = load_config(url=config.url, insecure=insecure)
        _report_status()


@app.command()
def logout() -> None:
    """Forget the stored session token (keeps the server URL)."""
    # Work from the file alone: `load_config()` merges the variables from the env and
    # cwd .env, and saving that back would persist env-derived values.
    file_data = _load_file()
    config = Config(
        url=file_data.get("url"),
        token=None,
        insecure=bool(file_data.get("insecure", False)),
    )
    config.save()
    success("Logged out — session token cleared.")
    if state.as_json:
        show({"logged_out": True})
    if os.getenv(ENV_TOKEN):
        warn(
            f"{ENV_TOKEN} is set in the environment (or a cwd .env) and still "
            "authenticates; unset it to fully log out."
        )


def session_info() -> dict[str, Any] | None:
    """Who the stored credential signs in as; None when it no longer does.

    `{ user, expires }` from next-auth for a browser session, the same plus
    `accessToken` from the app for a token.
    """
    with state.client() as client:
        if state.config.is_access_token:
            info = client.get("/api/access-tokens/current")
        else:
            # next-auth's own route: a bare object, not the envelope, and an
            # empty {} -- not a 401 -- when the cookie is missing or expired.
            info = client.get_raw("/api/auth/session")
    if not isinstance(info, dict) or not info.get("user"):
        return None
    # The cookie can outlive the Hive token inside it, which every route refuses.
    return None if info.get("error") else info


class Backend:
    """What an app may answer in its own way. Assign a subclass to `backend`."""

    def status(self) -> dict[str, Any]:
        """The `auth status` keys only the server knows."""
        info = session_info()
        if info is None:
            return {"detail": f"The login has expired. Run `{APP.name} login`."}
        user = info["user"]
        token = info.get("accessToken") or {}
        return {
            "authenticated": True,
            "user": user.get("username") or user.get("name"),
            "expires": token.get("expiresAt") or info.get("expires"),
        }

    def whoami(self) -> Any:
        """What `whoami` shows."""
        info = session_info()
        if info is None:
            raise NotAuthenticatedError()
        return info["user"]


backend = Backend()


def _login_status() -> tuple[dict[str, Any], int]:
    """The login the next command would use, checked against the server, and
    the exit code that says how it stands.

    `app`, `url`, `authenticated`, `user`, `method`, `source`, `expires` and
    `detail` mean the same in every Hive-org CLI (bluz, madash, peekaboo, dapi,
    pyhive); anything else is this app's own.
    """
    config = state.config
    status: dict[str, Any] = {
        "app": APP.name,
        "url": config.url,
        "authenticated": False,
        "user": None,
        "method": config.method,
        "source": None,
        "expires": None,
        "detail": None,
    }
    if config.token:
        status["source"] = (
            "flag"
            if state.explicit_token
            else "env"
            if os.getenv(ENV_TOKEN)
            else "saved"
        )
    if not (config.url and config.token):
        status["detail"] = f"Not logged in. Run `{APP.name} login`."
        return status, EXIT_NOT_AUTHENTICATED
    try:
        status.update(backend.status())
    except NotAuthenticatedError as exc:
        status["detail"] = str(exc)
    except CliError as exc:
        # Not a verdict on the login: the server could not be asked.
        return status | {"detail": str(exc)}, exc.exit_code
    code = 0 if status["authenticated"] else EXIT_NOT_AUTHENTICATED
    return status, code


def _report_status() -> None:
    status, exit_code = _login_status()
    show(status, title="Login")
    if exit_code:
        raise typer.Exit(exit_code)


@app.command("status")
def status() -> None:
    """Is there a working login, for whom and on which server? Exits 3 if not."""
    _report_status()


@app.command("config")
def show_config() -> None:
    """Show the resolved configuration (token is masked)."""
    config = load_config()
    data = {
        "configFile": str(config_location()),
        "url": config.url,
        "token": "<set>" if config.token else None,
        "method": config.method,
        "insecure": config.insecure,
    }
    show(data, title="Config")


@app.command()
def whoami() -> None:
    """Show who you are signed in as. Exits 3 when nobody is."""
    show(backend.whoami(), title="Logged in as")
