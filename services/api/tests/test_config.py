import os

import pytest
from app.core.config import Settings
from pydantic import ValidationError


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    """Keep these tests independent of the developer's SS_* variables."""
    for name in [n for n in os.environ if n.startswith("SS_")]:
        monkeypatch.delenv(name)


def make(**env):
    return Settings(_env_file=None, **env)


def test_defaults_need_no_credentials_or_keys():
    settings = make()
    assert settings.env == "local"
    assert settings.db_password.get_secret_value() == ""
    assert not any("key" in name or "token" in name for name in Settings.model_fields)


def test_reads_ss_environment_variables(monkeypatch):
    monkeypatch.setenv("SS_DB_HOST", "db.internal")
    monkeypatch.setenv("SS_DB_PORT", "6543")
    monkeypatch.setenv("SS_DB_PASSWORD", "s3cret")
    settings = Settings(_env_file=None)
    assert settings.db_host == "db.internal"
    assert settings.db_port == 6543
    assert settings.database_url.drivername == "postgresql+psycopg"
    assert settings.database_url.password == "s3cret"


def test_password_is_hidden_in_repr_and_url_string():
    settings = make(db_password="s3cret")
    assert "s3cret" not in repr(settings)
    assert "s3cret" not in str(settings.database_url)


def test_cors_origins_parse_from_comma_separated_env(monkeypatch):
    monkeypatch.setenv("SS_API_CORS_ORIGINS", "http://a.test:1, http://b.test:2")
    assert Settings(_env_file=None).api_cors_origins == ["http://a.test:1", "http://b.test:2"]


def test_wildcard_cors_is_rejected():
    with pytest.raises(ValidationError):
        make(api_cors_origins=["*"])


def test_invalid_port_is_rejected():
    with pytest.raises(ValidationError):
        make(db_port=70000)
