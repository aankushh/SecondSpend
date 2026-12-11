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
