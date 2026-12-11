# services/api

FastAPI backend foundation. Python 3.12, Pydantic 2, pydantic-settings, SQLAlchemy 2, Alembic, psycopg 3, managed with uv.

## Implemented

- `GET /api/v1/health/live`: process is up; never touches the database.
- `GET /api/v1/health/ready`: runs `SELECT 1` and `SELECT PostGIS_Version()`; `503` when either fails.
- Settings from `SS_*` environment variables, request ID middleware, consistent JSON errors, explicit-origin CORS, OpenAPI at `/api/v1/docs`.
- Alembic is configured and has **no revisions**. The API never creates tables.

No domain endpoints exist. See [API_SPECIFICATION](../../docs/API_SPECIFICATION.md) section 4a.

## Layout

```text
app/main.py        application factory
app/core           settings, error handlers, request ID
app/db             engine, health probes, empty declarative base
app/api/v1         versioned routes (health only)
app/modules        reserved for domain modules (empty)
migrations         Alembic environment (no versions)
tests              pytest
```

## Run without Docker

You need uv and a PostgreSQL with PostGIS (the Compose database from [infrastructure/docker](../../infrastructure/docker/README.md) works: `docker compose ... up -d db`).

```bash
cd services/api
uv sync
export SS_DB_HOST=127.0.0.1 SS_DB_PORT=55432 SS_DB_USER=secondspend SS_DB_NAME=secondspend SS_DB_PASSWORD=<your local password>
uv run uvicorn app.main:app --reload
```

Without a database the API still starts and `/health/live` works; `/health/ready` answers 503.

## Checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest                      # integration tests are skipped unless SS_DB_HOST is set
uv run alembic upgrade head        # needs the database; creates only an empty alembic_version table
```

Variables: see `.env.example` at the repository root (`SS_DB_*`, `SS_API_CORS_ORIGINS`, `SS_DB_CONNECT_TIMEOUT`, `SS_LOG_LEVEL`).
