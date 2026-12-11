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

## Run without Docker (separate terminal)

You need uv and a PostgreSQL with PostGIS (the Compose database from [infrastructure/docker](../../infrastructure/docker/README.md) works: `docker compose ... up -d db`, host port 55432 by default).

```bash
cd services/api
uv sync
export SS_DB_HOST=127.0.0.1 SS_DB_PORT=55432 SS_DB_USER=secondspend SS_DB_NAME=secondspend SS_DB_PASSWORD=<your local password>
uv run uvicorn app.main:app --reload
```

The API listens on `http://127.0.0.1:8000` (docs at `/api/v1/docs`). Run the web app in a second terminal ([apps/web](../../apps/web/README.md)). Without a database the API still starts and `/health/live` works; `/health/ready` answers 503.

| Variable | Default | Meaning |
| --- | --- | --- |
| `SS_ENV` | `local` | `local`, `test`, `staging` or `production` |
| `SS_DB_HOST`, `SS_DB_PORT`, `SS_DB_NAME`, `SS_DB_USER`, `SS_DB_PASSWORD` | `localhost`, `5432`, `secondspend`, `secondspend`, empty | Database connection; the password is only ever read from the environment |
| `SS_DB_CONNECT_TIMEOUT` | `3` | Seconds before a connection attempt fails |
| `SS_API_CORS_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated exact origins the browser may call from. **Add the new origin when you change the Vite port.** Wildcards are rejected at start-up |
| `SS_LOG_LEVEL` | `info` | `debug`, `info`, `warning`, `error` |
| `SS_LOG_FORMAT` | `json` | `json` (one object per line) or `text` |
| `SS_LOG_DIAGNOSTICS` | `false` | `true` adds tracebacks to logs. Local or test only; the API refuses to start with it in staging or production |

## Logging and errors

- Clients receive only the generic `internal_error` envelope with the request ID; never exception text.
- The log line for an unexpected exception holds the request ID, exception type, HTTP method and path. It never holds the exception message, request body, headers or credentials, because those can contain secrets or personal data. Uvicorn's own "Exception in ASGI application" traceback is also stripped.
- Tracebacks appear only with `SS_LOG_DIAGNOSTICS=true`, a local debugging opt-in. Treat such logs as sensitive and do not share them.
- Use the request ID from the response or `X-Request-ID` header to find the matching log line. Uvicorn access logs include the request path and query string; no endpoint takes personal data in a query string.

## Checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest                      # integration tests are skipped unless SS_DB_HOST is set
uv run alembic upgrade head        # needs the database; creates only an empty alembic_version table
```

Variables: see `.env.example` at the repository root (`SS_DB_*`, `SS_API_CORS_ORIGINS`, `SS_DB_CONNECT_TIMEOUT`, `SS_LOG_LEVEL`).
