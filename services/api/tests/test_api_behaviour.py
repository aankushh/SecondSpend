import pytest
from app.main import create_app
from fastapi.testclient import TestClient

from tests.conftest import unreachable_settings


def test_request_id_is_generated(client_without_db):
    response = client_without_db.get("/api/v1/health/live")
    assert len(response.headers["X-Request-ID"]) >= 8


def test_valid_incoming_request_id_is_kept(client_without_db):
    response = client_without_db.get(
        "/api/v1/health/live", headers={"X-Request-ID": "abc-12345678"}
    )
    assert response.headers["X-Request-ID"] == "abc-12345678"


def test_invalid_incoming_request_id_is_replaced(client_without_db):
    response = client_without_db.get(
        "/api/v1/health/live", headers={"X-Request-ID": "bad id <script>"}
    )
    assert response.headers["X-Request-ID"] != "bad id <script>"


def test_not_found_uses_error_envelope(client_without_db):
    response = client_without_db.get("/api/v1/nothing-here")
    assert response.status_code == 404
    error = response.json()["error"]
    assert error["code"] == "not_found"
    assert set(error) == {"code", "message", "details", "request_id"}
    assert error["request_id"] == response.headers["X-Request-ID"]


def test_method_not_allowed_uses_error_envelope(client_without_db):
    response = client_without_db.post("/api/v1/health/live")
    assert response.status_code == 405
    assert response.json()["error"]["code"] == "method_not_allowed"


def test_unhandled_error_is_generic_and_leak_free():
    app = create_app(unreachable_settings())

    @app.get("/boom")
    def boom():
        raise RuntimeError("secret-password-123 at /Users/someone/file.py")

    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.get("/boom")
    assert response.status_code == 500
    assert response.json()["error"]["code"] == "internal_error"
    assert "secret-password-123" not in response.text
    assert "Traceback" not in response.text
    assert response.headers.get("X-Request-ID")


def test_cors_allows_local_dev_origin_only(client_without_db):
    allowed = client_without_db.get(
        "/api/v1/health/live", headers={"Origin": "http://localhost:5173"}
    )
    assert allowed.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert "access-control-allow-credentials" not in allowed.headers
    other = client_without_db.get("/api/v1/health/live", headers={"Origin": "https://evil.example"})
    assert "access-control-allow-origin" not in other.headers


def test_openapi_documents_only_health_routes(client_without_db):
    schema = client_without_db.get("/api/v1/openapi.json").json()
    assert set(schema["paths"]) == {"/api/v1/health/live", "/api/v1/health/ready"}
    assert client_without_db.get("/api/v1/docs").status_code == 200


FAKE_DSN = "postgresql://secondspend:hunter2-db-password@db.internal:5432/secondspend"
FAKE_PERSON = "Asha Verma, Aadhaar 1234 5678 9012, asha.verma@example.org"
LEAKY_DETAIL = f"could not connect to {FAKE_DSN} for {FAKE_PERSON}"
FORBIDDEN_FRAGMENTS = (
    "hunter2-db-password",
    "postgresql://",
    "db.internal",
    "Asha Verma",
    "1234 5678 9012",
    "asha.verma@example.org",
)


def _client_raising(status_code: int, detail: object = LEAKY_DETAIL, headers=None) -> TestClient:
    from fastapi import HTTPException

    app = create_app(unreachable_settings())

    @app.get("/raise")
    def raise_it():
        raise HTTPException(status_code=status_code, detail=detail, headers=headers)

    return TestClient(app, raise_server_exceptions=False)


@pytest.mark.parametrize(
    ("status_code", "code", "message"),
    [
        (400, "bad_request", "The request was invalid"),
        (401, "unauthenticated", "Authentication is required"),
        (403, "forbidden", "You do not have permission to do this"),
        (404, "not_found", "The requested resource was not found"),
        (409, "conflict", "The request conflicts with the current state"),
        (429, "rate_limited", "Too many requests"),
        (503, "unavailable", "The service is temporarily unavailable"),
        (418, "http_error", "The request could not be completed"),
        (500, "http_error", "The request could not be completed"),
        (599, "http_error", "The request could not be completed"),
    ],
)
def test_http_exception_detail_is_never_returned(status_code, code, message):
    with _client_raising(status_code) as client:
        response = client.get("/raise", headers={"X-Request-ID": "req-leak-12345"})
    assert response.status_code == status_code
    error = response.json()["error"]
    assert error["code"] == code
    assert error["message"] == message
    assert error["details"] == []
    assert error["request_id"] == "req-leak-12345"
    full = response.text + str(dict(response.headers))
    for fragment in FORBIDDEN_FRAGMENTS:
        assert fragment not in full


def test_non_string_http_exception_detail_is_not_returned():
    with _client_raising(400, detail={"dsn": FAKE_DSN, "who": FAKE_PERSON}) as client:
        response = client.get("/raise")
    assert response.status_code == 400
    for fragment in FORBIDDEN_FRAGMENTS:
        assert fragment not in response.text


def test_only_allowlisted_headers_are_passed_on():
    headers = {
        "WWW-Authenticate": "Bearer",
        "X-Debug": FAKE_DSN,
        "Set-Cookie": "s=hunter2-db-password",
    }
    with _client_raising(401, headers=headers) as client:
        response = client.get("/raise")
    assert response.headers["www-authenticate"] == "Bearer"
    assert "x-debug" not in response.headers
    assert "set-cookie" not in response.headers
    assert "hunter2-db-password" not in str(dict(response.headers))


def test_405_keeps_allow_header_and_envelope(client_without_db):
    response = client_without_db.post("/api/v1/health/live")
    assert response.status_code == 405
    assert response.headers["allow"] == "GET"
    assert response.json()["error"]["message"] == "This method is not allowed for the resource"
