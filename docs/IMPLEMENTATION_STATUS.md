# Implementation Status

Last updated: 2026-12-11 (TSS-003 application foundation, pending review)

## Milestone: TSS-001 Project Foundation

**State:** Completed and merged into `main` (PR #1, merge commit 72c522f).

| Item | Status |
| --- | --- |
| Repository structure | Done |
| README, CONTRIBUTING, .gitignore, .editorconfig, .env.example | Done |
| Documentation set (`docs/`) | Done (initial drafts; proposals awaiting approval) |
| GitHub Actions: Markdown and structure validation | Done |

## Not implemented (by design in this milestone)

Frontend, backend, APIs, database tables or migrations, AI agents, data ingestion, any government data, any complaints.

## Next

See `ROADMAP.md`.

## Milestone: TSS-002 Shastri Nagar Civic Data Foundation

**State:** Merged into `main` (PR #2, merge commit e7d8533). The research content remains a **draft pending owner review**; human second review of research facts is still **pending**.

| Item | Status |
| --- | --- |
| Geography and jurisdiction research record | Drafted. Ward identity, AC and zone documented from official sources; **boundary geometry, streets and neighbours unresolved** |
| Department directory | Drafted. Only MCD zone and a DJB billing office have source-backed Ward 70 mappings; all other responsibilities unresolved |
| Government source register | Drafted: 27 sources identified; a minority actually retrieved and read (see the register) |
| Civic issue taxonomy | Proposal drafted, 14 categories, for owner review |
| Evidence and verification model | Proposal drafted |
| Database schema proposal | Revised; no migrations |
| Research and RTI gap register | Drafted: 17 gaps; **no RTI drafted for filing or submitted** |
| Human second review of research facts | **Pending.** No fact is marked human-verified; "Verified (primary)" means only that the cited official document was read by the research process, within the stated scope |
| Application code, database migrations, live government-data ingestion, RTI submissions | **None exist** |
| Research accuracy review (post-review corrections) | Done; corrections are listed in `GEOGRAPHY_AND_JURISDICTION.md` section 8 |

Not done in TSS-002 by design: code, migrations, scraping, agents, complaints, budgets, tenders, RTI submission, contact with officials.

## Milestone: TSS-003 zero-cost architecture rules

**State:** Completed and merged into `main` (PR #3). Documentation and CI only: the owner's *Zero Paid API and SaaS Dependency* rule (D-009 to D-015), `DEPENDENCY_REGISTER.md` and a partial-denylist dependency tripwire with its own tests.

## Milestone: TSS-003 application foundation

**State:** Implemented on branch `feature/TSS-003-application-foundation`; PR open, **not merged**. It is an engineering foundation, not a civic platform release.

### Implemented

| Item | Status |
| --- | --- |
| FastAPI app (`services/api`): settings, request ID, error envelope, CORS, OpenAPI | Done |
| `GET /api/v1/health/live` (no database dependency) | Done |
| `GET /api/v1/health/ready` (real `SELECT 1` and `PostGIS_Version()` queries; 503 when unhealthy) | Done |
| SQLAlchemy engine management; Alembic configured with **no revisions** | Done |
| PostgreSQL 16 + PostGIS via local Docker image, persistent volume, health checks | Done |
| Vue 3 dashboard shell (Vuetify, Pinia, Vue Router, strict TypeScript) | Done |
| Overview page shows real API, database and PostGIS status | Done |
| Seven module pages as honest "Not implemented yet" placeholders | Done |
| Backend tests (pytest), frontend component tests (Vitest), Playwright end-to-end tests | Done; results in the PR |
| CI: repository, dependency tripwire, backend, frontend and integration jobs | Done |
| Dependency register entries for everything installed | Done; licences verified against upstream licence files where marked |
| Node 26 LTS evaluated and adopted for Docker, CI and `engines` | Done; full frontend toolchain passed on Node 26.15 |
| Production-safe structured logging (request ID and exception type only; tracebacks local opt-in) with tests | Done |
| Known dev-only `npm audit` findings and psycopg LGPL disclosure | Documented (register 3a, Q-034, Q-035); no downgrade applied |

### Not implemented (by design)

Authentication and user management, complaints, jurisdiction or Ward 70 data, department routing, scraping, budgets, tenders, expenditure, RTI submission, AI agents or any LLM integration, production deployment, reverse proxy, and **any civic database table or migration**. `DATABASE_SCHEMA.md` is still an unapproved conceptual proposal.

### Proposed, awaiting architecture review

D-016 (toolchain versions incl. Node 26, answers Q-008), D-017 (API foundation conventions), D-018 (local development stack); open questions Q-033 (TypeScript 7), Q-034 (psycopg LGPL), Q-035 (dev-only npm audit findings).

### Known limitations

- Local development only. No production image, TLS, reverse proxy or hosting choice.
- The dev web server and API run with auto-reload and are not hardened.
- The PostGIS image is built from the Debian package because the community image has no arm64 build.
- `alembic upgrade head` creates an empty `alembic_version` table; no application table exists.
