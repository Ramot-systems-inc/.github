"""
Name: client.py
Purpose: HTTP client for an app's `/api/*`: signs requests in, joins addresses,
         unwraps the `{ status, data, error }` envelope and turns failures into
         the errors in errors.py. An app that answers otherwise subclasses it.
Created: 2026-12-24
Author: Michael K. Steinberg
"""

from __future__ import annotations

import time
from typing import Any, Self

import httpx

from .config import Config
from .errors import ApiError, CliError, LockedError, NotAuthenticatedError

_DEFAULT_TIMEOUT = 30.0

# GET is idempotent, so a transient network error (a dropped connection, a
# reset during a slow cut/export) is worth one bounded retry before surfacing
# a bare NetworkError. Writes (POST/PUT/PATCH/DELETE) are never retried here —
# retrying a write whose response was merely lost could double it up.
_GET_RETRY_ATTEMPTS = 3
_GET_RETRY_BACKOFF_SECONDS = 0.5

# The encrypted store is closed, or this login has not given its password.
_LOCKED_CODES = {"locked", "unverified", "db_password_required"}

# "Signed out", from routes that answer it with HTTP 200 and an error inside.
_SIGNED_OUT_NAMES = {"UserNotLoggedInError"}


def _may_be_json(response: httpx.Response) -> bool:
    """Not a file, by the first byte: decoding a big one as text is slow."""
    return response.content.lstrip()[:1] in (b"{", b"[")


def _message(error: dict[str, Any]) -> str:
    """An error object's text. The apps' own error classes serialize it as `status`."""
    for key in ("message", "status"):
        if isinstance(error.get(key), str):
            return str(error[key])
    return ""


class AppClient:
    """Authenticated HTTP client for the app's `/api/*` surface."""

    # Whether answers come as `{ status, data, error }`. An app that answers bare
    # JSON turns this off, since its data may well have a `status` of its own.
    enveloped = True

    def __init__(self, config: Config, *, timeout: float = _DEFAULT_TIMEOUT) -> None:
        self._config = config
        base_url = config.require_url()

        self._client = httpx.Client(
            base_url=base_url,
            cookies=config.cookies,
            headers={"Accept": "application/json"}
            | self.extra_headers()
            | config.auth_headers,
            timeout=timeout,
            follow_redirects=False,
            verify=not config.insecure,
        )

    def extra_headers(self) -> dict[str, str]:
        """Headers an app adds to every request."""
        return {}

    @property
    def config(self) -> Config:
        """The resolved configuration this client was built from."""
        return self._config

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        self._client.close()

    # --- verb helpers -------------------------------------------------------

    def get(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self.request("GET", path, params=params, retries=_GET_RETRY_ATTEMPTS)

    def post(
        self, path: str, *, json: Any = None, params: dict[str, Any] | None = None
    ) -> Any:
        return self.request("POST", path, json=json, params=params)

    def put(
        self, path: str, *, json: Any = None, params: dict[str, Any] | None = None
    ) -> Any:
        return self.request("PUT", path, json=json, params=params)

    def patch(
        self, path: str, *, json: Any = None, params: dict[str, Any] | None = None
    ) -> Any:
        return self.request("PATCH", path, json=json, params=params)

    def delete(
        self, path: str, *, json: Any = None, params: dict[str, Any] | None = None
    ) -> Any:
        return self.request("DELETE", path, json=json, params=params)

    def post_text(self, path: str, text: str) -> Any:
        """POST a raw text body -- for routes that read `request.text()`
        rather than JSON."""
        return self.request(
            "POST",
            path,
            content=text.encode("utf-8"),
            headers={"Content-Type": "text/plain; charset=utf-8"},
        )

    def post_files(
        self, path: str, *, files: list[tuple[str, tuple[str, bytes, str]]]
    ) -> Any:
        """POST multipart/form-data."""
        return self.request("POST", path, files=files)

    def get_raw(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        """GET a route that does **not** speak the response envelope.

        `/api/health` is the case this exists for. It answers a bare
        `{ status: "healthy" | "degraded" | "unhealthy", checks: {...} }`,
        which collides head-on with the envelope convention: `unwrap` sees a
        dict carrying a "status" key, finds it is not the success sentinel `0`,
        and raises — so the report can never be read through `get`. It also
        answers 503 when unhealthy, which is a real answer here, not a failure
        to report.
        """
        clean_params = (
            {k: v for k, v in params.items() if v is not None} if params else None
        )
        try:
            response = self._client.request("GET", path, params=clean_params)
        except httpx.RequestError as exc:
            raise ApiError("NetworkError", str(exc)) from exc

        if response.is_redirect or response.status_code == 401:
            raise self._not_authenticated(response)

        try:
            return response.json()
        except ValueError as exc:
            raise ApiError(
                "InvalidResponse", f"Server did not return valid JSON: {exc}"
            ) from exc

    def _not_authenticated(self, response: httpx.Response) -> CliError:
        """Why the server wants a login. A refused access token says why itself."""
        error = self.error_from(response)
        if isinstance(error, LockedError):
            return error
        if self._config.is_access_token and isinstance(error, ApiError):
            why = error.error_message or "not valid"
            return NotAuthenticatedError(f"The access token was refused: {why}")
        return NotAuthenticatedError()

    @staticmethod
    def error_from(response: httpx.Response) -> CliError:
        """Translate an errored response into the error to raise."""
        try:
            body = response.json()
        except ValueError:
            body = None
        error = body.get("error") if isinstance(body, dict) else None
        if isinstance(error, dict):
            if error.get("code") in _LOCKED_CODES:
                return LockedError()
            name = str(error.get("name") or error.get("code") or "Error")
            if name in _SIGNED_OUT_NAMES:
                return NotAuthenticatedError()
            return ApiError(
                name, _message(error), response.status_code, error.get("details")
            )
        if isinstance(body, dict) and error:
            return ApiError("Error", str(error), response.status_code)
        return ApiError(
            "HttpError",
            (response.text or response.reason_phrase)[:500],
            response.status_code,
        )

    # --- core ---------------------------------------------------------------

    def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: dict[str, Any] | None = None,
        retries: int = 1,
        content: bytes | None = None,
        headers: dict[str, str] | None = None,
        files: Any = None,
    ) -> Any:
        """
        Issue a request and unwrap the response envelope.

        Returns the `data` field on success; raises `ApiError` /
        `NotAuthenticatedError` on failure. `retries` bounds how many times a
        transient network error is retried (GET only — see `_GET_RETRY_ATTEMPTS`).
        """
        clean_params = (
            {k: v for k, v in params.items() if v is not None} if params else None
        )
        attempts = max(1, retries)
        last_error: httpx.RequestError | None = None
        response: httpx.Response | None = None
        for attempt in range(attempts):
            try:
                response = self._client.request(
                    method,
                    path,
                    json=json,
                    params=clean_params,
                    content=content,
                    headers=headers,
                    files=files,
                )
                break
            except httpx.RequestError as exc:
                last_error = exc
                if attempt + 1 < attempts:
                    time.sleep(_GET_RETRY_BACKOFF_SECONDS * (attempt + 1))
        if response is None:
            raise ApiError("NetworkError", str(last_error)) from last_error

        # A redirect on an API call means "log in" to a browser.
        if response.is_redirect or response.status_code == 401:
            raise self._not_authenticated(response)

        return self.unwrap(response)

    @classmethod
    def unwrap(cls, response: httpx.Response) -> Any:
        """The answer's data. Files (exports, pictures) come back as bytes."""
        if not response.content and not response.is_error:
            return None
        text = response.text.strip() if _may_be_json(response) else ""
        if "application/json" not in response.headers.get("content-type", "") and not (
            (text.startswith("{") and text.endswith("}"))
            or (text.startswith("[") and text.endswith("]"))
        ):
            if response.is_error:
                raise cls.error_from(response)
            return response.content
        try:
            body = response.json()
        except ValueError as exc:
            if response.is_error:
                raise cls.error_from(response) from exc
            raise ApiError(
                "InvalidResponse", f"Server did not return valid JSON: {exc}"
            ) from exc
        if cls.enveloped and isinstance(body, dict) and "status" in body:
            if body["status"] == 0:
                return body.get("data")
            raise cls.error_from(response)
        # Some endpoints answer with a bare JSON value.
        if response.is_error:
            raise cls.error_from(response)
        return body
