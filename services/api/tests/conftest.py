import os

import pytest
from app.core.config import Settings
from app.main import create_app
from fastapi.testclient import TestClient


def unreachable_settings(**overrides: object) -> Settings:
    """Settings pointing at a closed port so the database is certainly unavailable."""
    base = {"db_host": "127.0.0.1", "db_port": 1, "db_connect_timeout": 1}
    base.update(overrides)
    return Settings(_env_file=None, **base)  # type: ignore[arg-type]


@pytest.fixture
def client_without_db():
    with TestClient(create_app(unreachable_settings()), raise_server_exceptions=False) as client:
        yield client


@pytest.fixture
def client_with_db():
    """Uses SS_DB_* from the environment; for tests marked ``integration``."""
    if not os.environ.get("SS_DB_HOST"):
        pytest.skip("SS_DB_HOST not set; start PostGIS (see infrastructure/docker/README.md)")
    with TestClient(create_app(Settings(_env_file=None))) as client:
        yield client
