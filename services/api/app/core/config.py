"""Centralised, environment-based settings.

All values come from ``SS_*`` environment variables (or a local ``.env`` file that
is never committed). No setting requires a paid service or an API key.
"""

from functools import lru_cache
from typing import Annotated, Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SS_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    env: Literal["local", "test", "staging", "production"] = "local"
    log_level: Literal["debug", "info", "warning", "error"] = "info"

    db_host: str = "localhost"
    db_port: int = Field(default=5432, ge=1, le=65535)
    db_name: str = "secondspend"
    db_user: str = "secondspend"
    db_password: SecretStr = SecretStr("")
    # Seconds to wait for a database connection. Kept short so readiness answers quickly.
    db_connect_timeout: int = Field(default=3, ge=1, le=60)

    # Comma-separated list in the environment. Wildcards are refused.
    api_cors_origins: Annotated[list[str], NoDecode] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    @field_validator("api_cors_origins", mode="before")
    @classmethod
    def _split_origins(cls, value: object) -> object:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @field_validator("api_cors_origins")
    @classmethod
    def _no_wildcard(cls, value: list[str]) -> list[str]:
        if any("*" in origin for origin in value):
            raise ValueError("wildcard CORS origins are not allowed; list explicit origins")
        return value

    @property
    def database_url(self) -> URL:
        """SQLAlchemy URL (psycopg 3). Rendered with the password hidden when printed."""
        return URL.create(
            "postgresql+psycopg",
            username=self.db_user,
            password=self.db_password.get_secret_value() or None,
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
