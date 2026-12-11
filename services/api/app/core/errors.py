"""Consistent JSON error responses (docs/API_SPECIFICATION.md section 5).

Errors never include stack traces, credentials or personal data. Unexpected
exceptions are answered with a generic message. The server log records only the
request ID, exception type, method and path (never the exception message or
request body); tracebacks are logged only when local diagnostics are enabled
(see app/core/logging.py).
"""

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("app.errors")

_STATUS_CODES = {
    400: "bad_request",
    401: "unauthenticated",
    403: "forbidden",
    404: "not_found",
    405: "method_not_allowed",
    409: "conflict",
    422: "validation_error",
    429: "rate_limited",
    503: "unavailable",
}

# Public messages are fixed per status. ``HTTPException.detail`` is never sent to
# clients: code that raises it may put connection strings, SQL or personal data in it.
_PUBLIC_MESSAGES = {
    400: "The request was invalid",
    401: "Authentication is required",
    403: "You do not have permission to do this",
    404: "The requested resource was not found",
    405: "This method is not allowed for the resource",
    409: "The request conflicts with the current state",
    422: "Request validation failed",
    429: "Too many requests",
    503: "The service is temporarily unavailable",
}
_GENERIC_HTTP_MESSAGE = "The request could not be completed"
# Response headers from an HTTPException that are safe to pass on (fixed names only).
_SAFE_HEADERS = ("allow", "www-authenticate", "retry-after")


def request_id_of(request: Request) -> str | None:
    return getattr(request.state, "request_id", None)


def error_response(
    request: Request,
    status_code: int,
    code: str,
    message: str,
    details: list[dict[str, Any]] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    request_id = request_id_of(request)
    body = {
        "error": {
            "code": code,
            "message": message,
            "details": details or [],
            "request_id": request_id,
        }
    }
    out_headers = dict(headers or {})
    if request_id:
        out_headers["X-Request-ID"] = request_id
    return JSONResponse(status_code=status_code, content=body, headers=out_headers or None)


def register_error_handlers(app: FastAPI, diagnostics: bool = False) -> None:
    @app.exception_handler(StarletteHTTPException)
    async def http_error(request: Request, exc: StarletteHTTPException) -> JSONResponse:
        code = _STATUS_CODES.get(exc.status_code, "http_error")
        message = _PUBLIC_MESSAGES.get(exc.status_code, _GENERIC_HTTP_MESSAGE)
        safe_headers = {
            name: value
            for name, value in (exc.headers or {}).items()
            if name.lower() in _SAFE_HEADERS and "\n" not in value and "\r" not in value
        }
        return error_response(request, exc.status_code, code, message, headers=safe_headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
        # Report field locations and rule names only; never echo submitted values.
        details = [
            {"field": ".".join(str(part) for part in err["loc"]), "issue": err["type"]}
            for err in exc.errors()
        ]
        return error_response(
            request, 422, "validation_error", "Request validation failed", details
        )

    @app.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        logger.error(
            "unhandled_exception",
            extra={
                "request_id": request_id_of(request),
                "exception_type": type(exc).__name__,
                "method": request.method,
                "path": request.url.path,
            },
            # Traceback text may contain secrets; local opt-in only.
            exc_info=(type(exc), exc, exc.__traceback__) if diagnostics else None,
        )
        return error_response(request, 500, "internal_error", "An internal error occurred")
