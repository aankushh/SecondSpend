# infrastructure/docker

Local development stack (TSS-003): PostgreSQL 16 with PostGIS, the FastAPI API and the Vue dev server. **Local development only.** No production image, reverse proxy or deployment is defined (D-012 and D-018).

## Start

Needs Docker Engine with Compose. Run from the repository root:

```bash
cp infrastructure/docker/.env.example infrastructure/docker/.env
```

Edit `infrastructure/docker/.env` and set your own `SS_DB_PASSWORD`. The file is git-ignored; never commit it.

```bash
docker compose -f infrastructure/docker/compose.yaml --env-file infrastructure/docker/.env up --build
```

The first build downloads base images and installs the PostGIS package. Wait until all three services are healthy, then open the web address below.

## Ports and variables

| Service | Container port | Host address (default) | Variable |
| --- | --- | --- | --- |
| Web (Vite) | 5173 | `http://127.0.0.1:5173` | `SS_WEB_HOST_PORT` |
| API | 8000 | `http://127.0.0.1:8000` (docs at `/api/v1/docs`) | `SS_API_HOST_PORT` |
| PostgreSQL/PostGIS | 5432 | `127.0.0.1:55432` | `SS_DB_HOST_PORT` |

Required: `SS_DB_PASSWORD` (Compose refuses to start without it). Optional: `SS_DB_NAME`, `SS_DB_USER` and the three ports. All ports are bound to `127.0.0.1` only. If another program already uses 5173, set `SS_WEB_HOST_PORT` to a free port before starting; inside Compose the API's CORS origins follow it automatically (outside Compose you set `SS_API_CORS_ORIGINS` yourself).

## Variables passed to the API

Compose sets `SS_ENV=local`, `SS_LOG_FORMAT=text`, the `SS_DB_*` connection values and `SS_API_CORS_ORIGINS` from the web port. To see tracebacks in `docker compose logs api` while debugging, start with `SS_LOG_DIAGNOSTICS=true` in your shell or `.env` (local only; never share those logs).

## Run the web or API outside Docker against this database

Start only the database (`docker compose -f infrastructure/docker/compose.yaml --env-file infrastructure/docker/.env up -d db`) and follow the two-terminal steps in [apps/web](../../apps/web/README.md) and [services/api](../../services/api/README.md). Use host `127.0.0.1` and port `55432` (or your `SS_DB_HOST_PORT`). When the Vite port is not 5173, set `SS_API_CORS_ORIGINS` for the API as described there. Stop the Compose `api` and `web` containers first, or their ports clash.

## Verify

```bash
curl -s http://127.0.0.1:8000/api/v1/health/live
curl -s http://127.0.0.1:8000/api/v1/health/ready
```

`ready` should report `"status":"ready"` with a PostGIS version. Stop the database with `docker compose ... stop db`: `live` keeps answering 200 and `ready` answers 503.

## Data and cleanup

Database files live in the named volume `second-spend_db-data` and survive `down`. The init script in `infrastructure/database/init` runs only when the volume is first created. To delete all local data:

```bash
docker compose -f infrastructure/docker/compose.yaml --env-file infrastructure/docker/.env down -v
```

## Notes

- The database image is built from `postgres:16` plus the Debian PostGIS package because the community `postgis/postgis` image has no arm64 build.
- The API and web containers reload on source changes. They are not hardened.
