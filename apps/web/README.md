# apps/web

Internal dashboard shell: Vue 3, strict TypeScript, Vite, Vuetify, Pinia, Vue Router. It has no authentication and no civic data.

## What it shows

- **Overview** reads `GET /api/v1/health/live` and `/ready` and displays real API, PostgreSQL and PostGIS status.
- Jurisdictions, Grievances, Sources & Evidence, Investigations, Finance, Reports and Administration are "Not implemented yet" placeholders. They contain no sample data.

## Layout

```text
src/components   shared LoadingState, ErrorState, EmptyState, StatusCard, PageHeader
src/layouts      responsive sidebar and header
src/pages        one page per route
src/router       routes and navigation list
src/services/api API client (the only place that calls fetch)
src/stores       Pinia: connectivity only
src/types        API types
e2e              Playwright tests (need the running stack)
```

## Run without Docker (two terminals)

Needs Node.js 26 (`engines`, `.nvmrc`; D-016), uv, and a PostgreSQL with PostGIS (the Compose database works: see [infrastructure/docker](../../infrastructure/docker/README.md)).

**Terminal 1: API** (details in [services/api](../../services/api/README.md)):

```bash
cd services/api
uv sync
SS_DB_HOST=127.0.0.1 SS_DB_PORT=55432 SS_DB_USER=secondspend SS_DB_NAME=secondspend SS_DB_PASSWORD=<your local password> uv run uvicorn app.main:app --reload
```

**Terminal 2: web:**

```bash
cd apps/web
npm ci
npm run dev
```

Open the address Vite prints. The browser calls the API directly (no proxy):

| Setting | Where | Default | Purpose |
| --- | --- | --- | --- |
| `VITE_API_BASE_URL` | environment of `npm run dev` / `npm run build` | `http://localhost:8000` | Address the browser uses for the API; no trailing slash needed |
| `SS_API_CORS_ORIGINS` | environment of the **API** | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated exact origins allowed to call the API. No wildcards |

**If you change the Vite port**, for example `npx vite --port 5175` (the port is fixed, so Vite exits if it is taken), the page origin changes, so the API must allow it or the browser blocks every call and Overview shows "Backend unreachable". Restart the API with:

```bash
SS_API_CORS_ORIGINS=http://localhost:5175,http://127.0.0.1:5175 uv run uvicorn app.main:app --reload
```

The origin must match scheme, host and port exactly (`localhost` and `127.0.0.1` are different origins). If the API is not on port 8000, start the web app with `VITE_API_BASE_URL=http://localhost:<port>`. On a machine whose Node is older than 26, npm prints an `EBADENGINE` warning; the project is only tested on Node 26.

## Checks

```bash
npm run typecheck   # strict vue-tsc
npm run lint        # ESLint
npm test            # Vitest component tests
npm run build       # type check + production build
npm run test:e2e    # Playwright; needs the stack running; first run: npx playwright install chromium
```

Set `E2E_BASE_URL` if the web app is not on `http://localhost:5173`.
