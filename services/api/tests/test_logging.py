import io
import json
import logging

import pytest
from app.core.logging import build_formatter, setup_logging
from app.main import create_app
from fastapi.testclient import TestClient
from pydantic import ValidationError

from tests.conftest import unreachable_settings

SECRET = "hunter2-db-password"
LEAK = f"connection to postgresql://secondspend:{SECRET}@db failed; body={{'nric': 'AB123'}}"


def app_that_raises(**overrides):
    app = create_app(unreachable_settings(**overrides))

    @app.get("/boom")
    def boom():
        raise RuntimeError(LEAK)

    return app


def trigger(app):
    with TestClient(app, raise_server_exceptions=False) as client:
        return client.get("/boom", headers={"X-Request-ID": "req-test-12345"})


def formatted(caplog, settings):
    formatter = build_formatter(settings)
    return [formatter.format(r) for r in caplog.records if r.name == "app.errors"]


def test_response_is_generic_and_leak_free():
    response = trigger(app_that_raises(env="production"))
    assert response.status_code == 500
    assert response.json()["error"] == {
        "code": "internal_error",
        "message": "An internal error occurred",
        "details": [],
        "request_id": "req-test-12345",
    }
    for text in (response.text, str(response.headers)):
        assert SECRET not in text
        assert "AB123" not in text
        assert "RuntimeError" not in text


def test_production_log_has_ids_and_type_but_no_exception_text(caplog):
    settings = unreachable_settings(env="production")
    with caplog.at_level(logging.ERROR, logger="app.errors"):
        trigger(app_that_raises(env="production"))
    lines = formatted(caplog, settings)
    assert len(lines) == 1
    entry = json.loads(lines[0])
    assert entry["message"] == "unhandled_exception"
    assert entry["request_id"] == "req-test-12345"
    assert entry["exception_type"] == "RuntimeError"
    assert entry["path"] == "/boom"
    assert "traceback" not in entry
    assert SECRET not in lines[0]
    assert "AB123" not in lines[0]
    assert "Traceback" not in lines[0]


def test_text_format_without_diagnostics_also_leaks_nothing(caplog):
    settings = unreachable_settings(env="local", log_format="text")
    with caplog.at_level(logging.ERROR, logger="app.errors"):
        trigger(app_that_raises(env="local", log_format="text"))
    (line,) = formatted(caplog, settings)
    assert "request_id=req-test-12345" in line
    assert "exception_type=RuntimeError" in line
    assert SECRET not in line


def test_local_diagnostics_opt_in_adds_traceback_to_logs_but_not_responses(caplog):
    overrides = {"env": "local", "log_diagnostics": True}
    with caplog.at_level(logging.ERROR, logger="app.errors"):
        response = trigger(app_that_raises(**overrides))
    (line,) = formatted(caplog, unreachable_settings(**overrides))
    assert "Traceback" in json.loads(line)["traceback"]
    assert SECRET not in response.text
    assert "Traceback" not in response.text


@pytest.mark.parametrize("env", ["staging", "production"])
def test_diagnostics_refused_outside_local_and_test(env):
    with pytest.raises(ValidationError):
        unreachable_settings(env=env, log_diagnostics=True)


def test_setup_logging_writes_one_json_line_per_event_and_replaces_its_handler():
    stream = io.StringIO()
    settings = unreachable_settings(env="production")
    setup_logging(settings, stream)
    setup_logging(settings, stream)  # idempotent: must not duplicate output
    logging.getLogger("app.errors").error("hello", extra={"request_id": "r-1"})
    lines = stream.getvalue().strip().splitlines()
    assert len(lines) == 1
    assert json.loads(lines[0])["request_id"] == "r-1"


def test_uvicorn_error_logger_cannot_emit_tracebacks_without_diagnostics():
    setup_logging(unreachable_settings(env="production"), io.StringIO())
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    logger = logging.getLogger("uvicorn.error")
    logger.addHandler(handler)
    try:
        try:
            raise RuntimeError(LEAK)
        except RuntimeError:
            logger.error("Exception in ASGI application", exc_info=True)
    finally:
        logger.removeHandler(handler)
    output = stream.getvalue()
    assert "RuntimeError" in output
    assert SECRET not in output
    assert "Traceback" not in output
