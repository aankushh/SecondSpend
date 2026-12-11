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

## Run without Docker

Needs Node.js 22.12 or newer (Node 24 proposed, D-016) and the API running on `http://localhost:8000` (see [services/api](../../services/api/README.md)).

```bash
cd apps/web
npm ci
npm run dev
```

Open the address Vite prints (default `http://localhost:5173`). If another program already uses that port, Vite stops with an error because the port is fixed; free it or run `npx vite --port 5175`, and add that origin to `SS_API_CORS_ORIGINS` for the API. Set `VITE_API_BASE_URL` to point at a different API address.

## Checks

```bash
npm run typecheck   # strict vue-tsc
npm run lint        # ESLint
npm test            # Vitest component tests
npm run build       # type check + production build
npm run test:e2e    # Playwright; needs the stack running; first run: npx playwright install chromium
```

Set `E2E_BASE_URL` if the web app is not on `http://localhost:5173`.
