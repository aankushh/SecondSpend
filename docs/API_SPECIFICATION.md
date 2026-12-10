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

Standard HTTP status codes; error codes are stable, machine-readable strings. Errors never leak stack traces, secrets or personal data.

## 6. Other conventions

Idempotency keys for creating complaints; rate limiting; request IDs propagated to audit logs; OpenAPI generated from code and checked in CI once the backend exists.
