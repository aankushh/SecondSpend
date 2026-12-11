"""Database and PostGIS health probes using real queries."""

from dataclasses import dataclass

from sqlalchemy import Engine, text
from sqlalchemy.exc import SQLAlchemyError


@dataclass(frozen=True)
class ProbeResult:
    ok: bool
    reason: str | None = None  # short machine code, never an exception message
    version: str | None = None


def check_database(engine: Engine) -> ProbeResult:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return ProbeResult(ok=False, reason="unreachable")
    return ProbeResult(ok=True)


def check_postgis(engine: Engine) -> ProbeResult:
    try:
        with engine.connect() as connection:
            version = connection.execute(text("SELECT PostGIS_Version()")).scalar_one()
    except SQLAlchemyError:
        # Either the database is unreachable or the extension is not installed.
        return ProbeResult(ok=False, reason="unavailable")
    return ProbeResult(ok=True, version=str(version).split()[0])
