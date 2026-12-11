"""Database connection management.

Creating an engine does not connect, so the API starts and answers liveness
even when PostgreSQL is down. Connections are opened only when used.
"""

from sqlalchemy import Engine, create_engine

from app.core.config import Settings


def create_db_engine(settings: Settings) -> Engine:
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=5,
        connect_args={"connect_timeout": settings.db_connect_timeout},
    )
