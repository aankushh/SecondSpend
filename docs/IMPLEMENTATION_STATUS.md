# Implementation Status

Last updated: 2026-12-13 (TSS-004B authority and responsibility research, pending review)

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

**State:** Completed and merged into `main` (PR #4, merge commit `8dff98b5ea1adc60b9730f9a312fca53903d9422`). It is an engineering foundation, not a civic platform release.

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

## Milestone: TSS-004A Ward 70 geographic evidence and scope verification

**State:** Merged into `main` (PR #5, merge commit `aa162fd2b35d3b80cd062ff9dc6ea0c84ff87fc6`). Human second review of its transcribed values is still pending.

Research and evidence milestone. No application code, API, database table, migration or frontend change.

### Done

- 19 Ward 70 locality rows with complete EB lists recorded (`WARD_70_EB_REGISTER.md`, `docs/research-data/ward-70/*.csv`); totals reconcile to the printed 78,483 and 7,232.
- Cross-reference to AC 19 Annexure-3 (SEC): 146 EB rows matched on a composite key; all 19 row populations reconcile exactly; ambiguities and source anomalies reported, not repaired.
- SRC-005 corrected (map is retrievable) and its reuse restrictions recorded; SRC-028 to SRC-030 added; GAP-001 and GAP-003 reassessed; G-008 corrected; scope recommendation and a **draft, unsent** permission request added to `GEOGRAPHY_AND_JURISDICTION.md`.
- `check-ward70-register.py` consistency check wired into `check-structure.sh`, which also fails if map/PDF/geodata/image files are tracked.

### Not done / limits

- All extracted values are machine-transcribed (Annexure-3 by OCR plus page-by-page reading) and **pending human second review**; nothing is `human_verified` or `physically_verified`.
- No usable boundary polygon: the official map is restricted and **no map PDF, image or derivative is committed or digitised** (G-009 open). Nothing was sent to any authority and no RTI was filed.
- Annexure-3 pages for census-ward-74 EBs outside Ward 70 were not transcribed.
- Q-001, Q-013, Q-014 and Q-021 remain open; the pilot-scope text is a recommendation, not a decision, and no owner approval of Q-014 is recorded.

## Milestone: TSS-004C Ward 70 road and drain responsibility evidence

**State:** Research milestone on branch `feature/TSS-004C-road-drain-responsibility` (started from `main` after TSS-004B PR #6 merged, merge commit `82bc9207a7f86a40379437894e8541d9a57108e7`); PR #7 open, **not merged** (under review). No application code, API, database table or migration, and **no automated routing**.

- CSV schema corrected in review: `ward70_locality_row_sno` (locality row serials) and `eb_reference` (blank everywhere); a standard-library validator and tests (`check-ward70-road-evidence.py`, 15 tests including negative tests) run in `check-structure.sh` and `tests/ward70-register/run-tests.sh`.
- MCD notified-roads portal queried for all three road types (2,244 rows); PWD roads inventory (1,326 roads) and PWD drain dataset (3,558 segments) read; results in `docs/research-data/ward-70/ward70_road_evidence.csv` (291 rows, all pending human review).
- **No road or drain has sufficiently precise responsibility evidence.** Name matches exist; lists conflict on several stretches; ownership, construction and maintenance are not distinguished by either portal.
- Principal DMC Act still not retrieved (GAP-018). GAP-004 and GAP-005 narrowed, not closed; GAP-023 to GAP-025 added. Q-001, Q-013, Q-014, Q-015 and Q-021 remain open; human second review pending.

## Milestone: TSS-004B Ward 70 authority and service responsibility evidence research

**State:** Merged into `main` (PR #6, merge commit `82bc9207a7f86a40379437894e8541d9a57108e7`). Research milestone. No application code, API, database table or migration. **Not complete:** substantial responsibilities remain unverified.

### Done

- `AUTHORITY_RESPONSIBILITY_REGISTER.md`: 15 records across the requested issue categories, each keeping mandate, area jurisdiction and asset responsibility separate; routing eligibility `no` for all.
- 17 sources added (SRC-031 to SRC-047) with retrieval dates and SHA-256 values; 14 retrieved and read at least in part (SRC-038 retrieval incomplete, SRC-047 unreachable, SRC-041 to SRC-044 are lead pages not queried).
- Mandate evidence verified for DJB (Act s.9(1)); the 2022 constitution of the single MCD verified; DERC licence schedules read (zone codes only).
- Directory and gap register updated; five new gaps added (GAP-018 to GAP-022); **no gap closed**.

### Not established

- Which authority owns or operates any specific Ward 70 asset.
- MCD statutory functions (principal Act not retrievable), PWD, DDA, DUSIB, DPCC, education, health, police, streetlight and sanitation responsibility.
- The distribution licensee for Ward 70 localities.
- All findings are unreviewed by a human. Q-001, Q-013, Q-014, Q-015 and Q-021 remain open.
