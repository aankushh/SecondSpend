# API Specification (Proposal)

> **Status:** Conventions only. **No endpoints are implemented.** Detailed contracts are owned by the architecture lead and will be added when approved.

## 1. Proposed API domains

`/jurisdictions`, `/complaints`, `/issues`, `/authorities`, `/evidence`, `/sources`, `/documents`, `/finance` (budgets, tenders, expenditure), `/legal`, `/rti`, `/reports`, `/agents` (future), `/users`, `/audit`.

## 2. Versioning

URL-prefix versioning: `/api/v1/...`. Breaking changes require a new major version; additive changes do not. Deprecations are announced in `DECISION_LOG.md`.

## 3. Endpoint naming conventions

- Plural, lower-case, kebab-case nouns: `/api/v1/complaints`, `/api/v1/admin-units`.
- Resource identifiers are UUIDs: `/api/v1/complaints/{complaint_id}`.
- Actions that are not CRUD use a sub-resource verb: `POST /api/v1/complaints/{id}/route`.
- JSON fields use `snake_case`. Timestamps are ISO 8601 UTC.
- Pagination: cursor-based (`limit`, `cursor`). Filtering via query parameters.

## 4. Authentication requirements (proposed)

- All endpoints require authentication unless explicitly listed as public.
- Authorisation is role-based and enforced on the server (see `SECURITY.md`).
- Mechanism (e.g. OIDC vs. first-party) is undecided: `DECISION_LOG.md` Q-002.

## 4a. Implemented in TSS-003

Only two endpoints exist. Everything else in this document is proposed.

| Endpoint | Behaviour |
| --- | --- |
| `GET /api/v1/health/live` | `200 {"status":"ok","request_id":"..."}` while the process runs. Does not touch the database |
| `GET /api/v1/health/ready` | `200` with `"status":"ready"` when PostgreSQL answers `SELECT 1` and `SELECT PostGIS_Version()` succeeds; `503` with `"status":"unavailable"` otherwise. Body: `checks.database` and `checks.postgis`, each `{status, reason, version}`. `reason` is a short code (`unreachable`, `unavailable`, `skipped`), never an exception message |

Also implemented: `X-Request-ID` on every response (a valid incoming value of 8-64 characters `[A-Za-z0-9._-]` is kept, otherwise a UUID is generated), the error envelope in section 5, explicit-origin CORS (no wildcard, no credentials, `GET` and `OPTIONS` only), and OpenAPI at `/api/v1/openapi.json` with interactive docs at `/api/v1/docs`. Authentication is not implemented. See `DECISION_LOG.md` D-017.

## 5. Error response convention

Problem-details style JSON:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Human-readable summary",
    "details": [{"field": "category", "issue": "unknown value"}],
    "request_id": "uuid"
  }
}
```

Standard HTTP status codes; error codes are stable, machine-readable strings. Errors never leak stack traces, secrets or personal data. `message` is a fixed public text per status code (a generic text for unlisted statuses); the text of an exception raised inside the application, including `HTTPException.detail`, is never returned. TSS-003 implements this envelope for HTTP errors, validation errors (`details` hold field and rule names, never submitted values) and unexpected errors (`internal_error`, generic message; the server log keeps only request ID, exception type, method and path; tracebacks only with the local `SS_LOG_DIAGNOSTICS` opt-in).

## 6. Other conventions

Idempotency keys for creating complaints; rate limiting; request IDs propagated to audit logs; OpenAPI generated from code and checked in CI once the backend exists.
