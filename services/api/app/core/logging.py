"""Structured, production-safe logging.

Defaults: one JSON object per line, no tracebacks, no exception messages.
Exception *messages* can contain credentials, SQL parameters or personal data,
so only the exception type and the request ID are logged. Tracebacks are an
explicit local-debugging opt-in (``SS_LOG_DIAGNOSTICS=true``) that is refused
when ``SS_ENV`` is ``staging`` or ``production``.
"""

import json
import logging
import sys
from datetime import UTC, datetime
from typing import IO

from app.core.config import Settings

_OWN_HANDLER = "second_spend_handler"
# Structured fields that callers may attach with ``extra=``.
_FIELDS = ("request_id", "exception_type", "method", "path")


class JsonFormatter(logging.Formatter):
    def __init__(self, include_traceback: bool = False) -> None:
        super().__init__()
        self.include_traceback = include_traceback

    def format(self, record: logging.LogRecord) -> str:
        entry: dict[str, object] = {
            "time": datetime.fromtimestamp(record.created, UTC).isoformat(timespec="milliseconds"),
            "level": record.levelname.lower(),
            "logger": record.name,
            "message": record.getMessage(),
        }
        for name in _FIELDS:
            value = getattr(record, name, None)
            if value is not None:
                entry[name] = value
        if self.include_traceback and record.exc_info:
            entry["traceback"] = self.formatException(record.exc_info)
        return json.dumps(entry, default=str)


class TextFormatter(logging.Formatter):
    """Readable local output. Still omits tracebacks unless diagnostics are on."""

    def __init__(self, include_traceback: bool = False) -> None:
        super().__init__("%(asctime)s %(levelname)s %(name)s %(message)s")
        self.include_traceback = include_traceback

    def format(self, record: logging.LogRecord) -> str:
        line = super().format(record)
        extras = " ".join(f"{n}={getattr(record, n)}" for n in _FIELDS if hasattr(record, n))
        if extras:
            line = f"{line} {extras}"
        if self.include_traceback and record.exc_info:
            line = f"{line}\n{self.formatException(record.exc_info)}"
        return line


def build_formatter(settings: Settings) -> logging.Formatter:
    cls = JsonFormatter if settings.log_format == "json" else TextFormatter
    return cls(include_traceback=settings.log_diagnostics)


class StripTracebackFilter(logging.Filter):
    """Removes tracebacks from records of third-party loggers (for example uvicorn).

    Uvicorn logs "Exception in ASGI application" with the full traceback, whose
    last line is the exception message. Without diagnostics only a generic line
    is kept; the application's own ``unhandled_exception`` record has the details
    that are safe to keep (request ID, exception type).
    """

    def filter(self, record: logging.LogRecord) -> bool:
        if record.exc_info:
            exc_type = record.exc_info[0]
            record.msg = (
                f"{record.getMessage()} (exception_type={getattr(exc_type, '__name__', '?')})"
            )
            record.args = None
            record.exc_info = None
            record.exc_text = None
        record.stack_info = None
        return True


def setup_logging(settings: Settings, stream: IO[str] | None = None) -> None:
    """Install (or replace) this application's single root handler."""
    root = logging.getLogger()
    for handler in list(root.handlers):
        if getattr(handler, _OWN_HANDLER, False):
            root.removeHandler(handler)
    handler = logging.StreamHandler(stream or sys.stderr)
    setattr(handler, _OWN_HANDLER, True)
    handler.setFormatter(build_formatter(settings))
    root.addHandler(handler)
    root.setLevel(settings.log_level.upper())

    # Uvicorn installs its own handlers and does not propagate; guard its logger directly.
    uvicorn_errors = logging.getLogger("uvicorn.error")
    for existing in [f for f in uvicorn_errors.filters if isinstance(f, StripTracebackFilter)]:
        uvicorn_errors.removeFilter(existing)
    if not settings.log_diagnostics:
        uvicorn_errors.addFilter(StripTracebackFilter())
