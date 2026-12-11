import pytest


def test_live_ok_without_database(client_without_db):
    response = client_without_db.get("/api/v1/health/live")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["request_id"] == response.headers["X-Request-ID"]


def test_ready_unavailable_when_database_down(client_without_db):
    response = client_without_db.get("/api/v1/health/ready")
    assert response.status_code == 503
    body = response.json()
    assert body["status"] == "unavailable"
    assert body["checks"]["database"] == {
        "status": "unavailable",
        "reason": "unreachable",
        "version": None,
    }
    assert body["checks"]["postgis"]["status"] == "unavailable"
    assert body["checks"]["postgis"]["reason"] == "skipped"


def test_ready_does_not_leak_connection_details(client_without_db):
    text = client_without_db.get("/api/v1/health/ready").text.lower()
    for forbidden in ("127.0.0.1", "password", "traceback", "psycopg", "secondspend"):
        assert forbidden not in text


@pytest.mark.integration
def test_ready_ok_with_postgis(client_with_db):
    response = client_with_db.get("/api/v1/health/ready")
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "ready"
    assert body["checks"]["database"]["status"] == "ok"
    assert body["checks"]["postgis"]["status"] == "ok"
    assert body["checks"]["postgis"]["version"]
