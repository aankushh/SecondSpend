# Decision Log

Decisions are recorded here. Only the project owner and architecture lead approve decisions. Engineering must not alter major decisions unilaterally.

## Approved decisions

| ID | Date | Decision | Source |
| --- | --- | --- | --- |
| D-001 | 2026-12-11 | Initial pilot: Shastri Nagar, Delhi, MCD Ward 70, subject to boundary verification (Q-001). | TSS-001 assignment |
| D-002 | 2026-12-11 | Initial frontend direction: React, TypeScript, Vite. **Superseded by D-010.** | TSS-001 assignment |
| D-003 | 2026-12-11 | Initial backend direction: Python, FastAPI, Pydantic. | TSS-001 assignment |
| D-004 | 2026-12-11 | Initial data direction: PostgreSQL, PostGIS, pgvector when required. | TSS-001 assignment |
| D-005 | 2026-12-11 | AI: LLM-agnostic; LangGraph for future orchestration; source-grounded retrieval; structured agent communication. **Amended by D-013** (AI optional, no required commercial LLM; LangGraph to be re-evaluated). | TSS-001 assignment |
| D-006 | 2026-12-11 | Infrastructure: Docker, GitHub Actions, environment-based configuration, automated testing. **Amended by D-012** (single VPS; Docker optional; GitHub Actions development-only). | TSS-001 assignment |
| D-007 | 2026-12-11 | Architecture style: modular monolith (as listed in the assignment's ARCHITECTURE.md scope). | TSS-001 assignment |
| D-008 | 2026-12-11 | Work on feature branches; no direct pushes to `main`; changes land via pull request. | TSS-001 assignment |

## Decisions from the owner's cost rule (2026-12-11)

Source for all rows: project owner directive "TSS Project Rule: Zero Paid API and SaaS Dependency", 2026-12-11. Recorded by engineering; the architecture lead should review.

| ID | Decision |
| --- | --- |
| D-009 | **Zero paid API and SaaS dependency (permanent, absolute).** The application must **never** use paid API keys, commercial LLM APIs, metered AI services or paid SaaS integrations, **not even as optional adapters**. The owner's rule is absolute and permanent. An exception exists only if the project owner explicitly changes this rule by recording a new decision in this log; engineering and reviewers cannot grant one. Optional adapters are allowed only if they are local or self-hosted, or genuinely free, and only if they cannot silently incur charges (no payment method attached, no usage-based or overage billing path, no key tied to a billable account). The application must work without any adapter. No free trial, free tier or free quota is assumed permanent. A violation fails architecture review. The only planned production cash cost is the owner's hosting plan. Claude Pro is a manual development tool, not an application dependency. |
| D-010 | **Frontend: Vue 3, TypeScript, Vite, Vuetify, Pinia, Vue Router; Leaflet for map rendering** (tile provider separately evaluated). Supersedes D-002. |
| D-011 | **Backend and data:** Python, FastAPI, Pydantic, SQLAlchemy, Alembic; PostgreSQL and PostGIS (pgvector only if required); pypdf, pdfplumber, Tesseract; GeoPandas, Shapely; Python HTTP clients, Scrapy, Playwright when necessary; pytest, Vitest, Playwright, Ruff, ESLint. Extends D-003 and D-004. |
| D-012 | **Hosting:** single VPS with Nginx or Caddy, same-host FastAPI and PostgreSQL/PostGIS, local disk for documents, local logs, scheduled local backups, Let's Encrypt. No managed cloud database, paid object storage, hosted monitoring or hosted queue. Amends D-006. |
| D-013 | **AI:** no LLM integration in TSS-003. Future AI sits behind a provider-independent interface, is optional, local/self-hosted only (never a commercial or metered AI service, even as an adapter), and needs no production API key. Local inference (Ollama or another open-source runtime) is investigated only after actual VPS RAM, CPU and GPU are known. Claude Pro is a manual development aid, not an application API. Amends D-005. |
| D-014 | **Scraping:** official downloads, public datasets, official APIs and manual uploads first. Automation must follow each source's terms, licence and law. No paid proxies, CAPTCHA solvers or scraping platforms, and no bypassing of protections. |
| D-015 | **Dependency control:** `DEPENDENCY_REGISTER.md` records name, purpose, licence, self-hosting, key requirement, cost and privacy for every dependency and external service. TSS-003 must build and run locally from open-source dependencies without paid credentials. |

## Decisions proposed in TSS-003 (application foundation)

Engineering proposals; they stay **proposed** until the architecture lead confirms them. None changes D-009.

| ID | Decision |
| --- | --- |
| D-016 | **Toolchain versions (proposed, answers Q-008).** Node.js 26 (Active LTS since 2026-10-28, supported to 2029-04) in Docker, CI and `engines >=26`; the whole frontend toolchain (Vite 8.4, Vitest 5.1, ESLint 10, TypeScript 6.0, vue-tsc, Playwright 1.66, Vuetify 4.4) was run on Node 26.15 in a clean container (`npm ci`, lint, strict type check, 21 tests, production build) and in the Compose and CI integration job; no incompatibility found. Node 24 is in Maintenance LTS (to 2028-04) and was the earlier proposal; Python 3.12 (security support to 2028-10), pinned `>=3.12,<3.14`; PostgreSQL 16 (supported to 2028-11) with PostGIS 3.x from the Debian package; TypeScript `~6.0` (typescript-eslint supports `<6.1`; TypeScript 7 is not yet supported by the lint toolchain, see Q-033); npm for the frontend; uv for Python with a committed `uv.lock`. Support dates from endoflife.date, read 2026-12-11. |
| D-017 | **API foundation conventions.** All routes live under `/api/v1`. `GET /health/live` never touches the database. `GET /health/ready` runs `SELECT 1` and `SELECT PostGIS_Version()` and returns 503 with a body naming which check failed (machine reason only, no exception text). Every response carries `X-Request-ID` (a valid incoming one is kept, otherwise a UUID is generated). Errors use the envelope in `API_SPECIFICATION.md` section 5. CORS allows only explicit origins, never `*`, no credentials. The API never creates tables on startup. |
| D-018 | **Local development stack.** Docker Compose runs PostGIS, API and Vue dev server on `127.0.0.1` only. The database image is built from `postgres:16` plus the Debian `postgresql-16-postgis-3` package because the community `postgis/postgis` image has no arm64 build. Local development only; no production image, reverse proxy or deployment is chosen (D-012 stays open). |
| D-019 | **Pilot scope (answers Q-014, approved 2026-12-11).** The pilot scope is the official MCD Ward 70 (Shastri Nagar) administrative unit under the 2022 delimitation, defined by its SEC locality rows and EB list (`WARD_70_EB_REGISTER.md`). Records that mention only "Shastri Nagar" are not auto-assigned to Ward 70; assignment needs a sufficiently precise address, EB or equivalent reference. Uncertain or out-of-scope records are preserved with an explicit scope status and never discarded solely because the boundary match is unknown. Does not close Q-001, Q-013 or Q-021. Source: project owner, chosen in the TSS-004A review ("Option 1 - Official Ward 70 as the pilot scope, with uncertain-location handling"). |

## Unresolved questions (need project-owner / architecture-lead decision)

| ID | Question |
| --- | --- |
| Q-001 | Authoritative source and process for verifying the Shastri Nagar / Ward 70 boundary. |
| Q-002 | Authentication mechanism (OIDC provider vs. first-party). |
| Q-003 | Hosting and deployment target; secret store. |
| Q-004 | Data retention periods and deletion policy. |
| Q-005 | Privacy and DPDP Act obligations; whether anonymous complaints are allowed. |
| Q-006 | Supported languages (English, Hindi, others). |
| Q-007 | Repository licence and public/private visibility. |
| Q-008 | Python/Node version targets, package managers and linters. **Proposed answer in D-016 (Node 26, Python 3.12, PostgreSQL 16, uv, npm); awaiting architecture review.** |
| Q-009 | Git branching model beyond feature branches; required reviewers / CODEOWNERS handles. |
| Q-010 | Evidence classification scheme in `DATA_GOVERNANCE.md` (A-F is a proposal). |
| Q-011 | ~~LLM provider(s) and data-handling terms~~ **Closed by D-009 and D-013:** no commercial LLM API or metered AI service is used, not even as an optional adapter. Nothing remains to decide about providers. Only local inference stays open: feasibility on the VPS (Q-030) and the licence terms of any local model. A commercial provider could be considered again only if the owner explicitly changes D-009. |
| Q-012 | ~~Task queue and object storage choices~~ Narrowed by D-012: no hosted queue or paid object storage. Remaining: see Q-028. |

## Research findings recorded in TSS-002 (not decisions)

These are findings from official sources, pending human second review. They do not change any approved decision. Details and citations are in `GEOGRAPHY_AND_JURISDICTION.md`.

| ID | Date | Finding | Effect on existing items |
| --- | --- | --- | --- |
| F-001 | 2026-12-11 | State Election Commission and MCD documents list a ward numbered 70 named Shastri Nagar, in AC 19 Sadar Bazar and City S.P. Zone. | Supports D-001. Q-001 is **partly** answered: ward identity is documented; the boundary geometry is not (see Q-013). |
| F-002 | 2026-12-11 | Official sources contain more than one "Shastri Nagar" (also colonies in Geeta Colony ward 210 and a Shastri Park ward 213, both Shahdara South Zone). | Raises Q-014. |
| F-003 | 2026-12-11 | The delimitation order defines wards by enumeration-block lists and maps; no written boundary description was found. | Raises Q-013. |
| F-004 | 2026-12-11 | The Ward 70 individual map is listed by the SEC. **Corrected in TSS-004A:** the file is retrievable at `https://sec.delhi.gov.in/sites/default/files/SEC/universal-tab/ward_70_shastri_nagar.pdf` (the TSS-002 URL was outdated), but it is marked restricted and may not be reused without written permission of Geospatial Delhi Limited. Original TSS-002 wording: "was not retrievable from the research environment". | Boundary remains unresolved for reuse (G-009). |
| F-006 | 2026-12-11 | TSS-004A: the 19 Ward 70 EB rows (78,483 total / 7,232 SC) were cross-referenced to AC 19 Annexure-3 (146 EB rows); every row reconciles to its printed populations. Census-ward-74 ranges contain suffixed EBs (73_x, 75_x, 82_x), an interpretation noted in `WARD_70_EB_REGISTER.md`. All values machine-transcribed, pending human second review. | Narrows GAP-003; supports Q-001 evidence only. |
| F-007 | 2026-12-11 | TSS-004A recommends (not decides) pilot scope = official Ward 70 administrative unit (`GEOGRAPHY_AND_JURISDICTION.md` section 10). | Q-001, Q-013 and Q-021 remain open; the owner approved this scope as D-019, which answers Q-014. |
| F-005 | 2026-12-11 | The TSS-001 evidence classes A-F in `DATA_GOVERNANCE.md` mix source authenticity and source type. TSS-002 proposes six separate dimensions (`EVIDENCE_VERIFICATION_MODEL.md`); the A-F class may remain as a summary label. | Not changed; flagged for Q-010. |

## Additional unresolved questions (TSS-002)

| ID | Question |
| --- | --- |
| Q-013 | How may boundary geometry be created and reviewed (digitising an official map is an interpretation step)? Who approves it? |
| Q-014 | ~~For the pilot, does "Shastri Nagar" mean exactly Ward 70, or the colloquial locality?~~ **Answered by the owner: D-019.** |
| Q-015 | What evidence standard is required before an authority is mapped as responsible for an asset or area? |
| Q-016 | Should every retrieved source file be stored with its hash in a restricted store, and where (licence review pending)? |
| Q-017 | Scope of the two-person review rule for public claims. |
| Q-018 | What counts as "independent" corroboration between government sources? |
| Q-019 | Field inspector qualification, safety and privacy protocol. |
| Q-020 | Who provides legal review of draft RTI questions, and who is authorised to file them? |
| Q-021 | SRID for stored geometry and projected CRS for measurements. |
| Q-022 | Parallel units (assembly constituency, police district) in one table or separate tables. |
| Q-023 | Polymorphic references versus per-entity link tables. |
| Q-025 | Proposal to separate private reporter information from public complaint content (`reporter_profile`, visibility and redacted fields; `DATABASE_SCHEMA.md` section 18). Approve, change or reject. |
| Q-026 | Map tile provider for Leaflet that costs nothing and respects the provider's usage terms (options include self-hosted tiles or serving static official ward maps). Undecided; no tile provider is approved. |
| Q-027 | Nginx or Caddy. |
| Q-028 | Background job approach without a hosted queue (PostgreSQL-backed jobs or a local scheduler). |
| Q-029 | Off-host backup solution. It must be genuinely free or self-hosted; paid backup services, including hosting add-ons, are excluded (D-009). |
| Q-030 | VPS specification (RAM, CPU, GPU, disk): needed before judging local model inference. |
| Q-031 | Whether LangGraph is still wanted at the agent phase, and whether its tracing features stay disabled. |
| Q-032 | Whether continued use of GitHub Actions is acceptable given its free allowance is not guaranteed (checks also run locally). |
| Q-033 | TypeScript 7 (native compiler) is current but the lint toolchain supports only `<6.1`. When should the project move, and is the TypeScript 6 pin acceptable meanwhile (D-016)? |
| Q-034 | psycopg 3 is LGPL-3.0-only. Is use of the unmodified library acceptable, and what review applies if the application is ever redistributed or the driver is bundled? |
| Q-035 | Five moderate, development-only `npm audit` findings (rechecked 2026-12-11; exact packages and mitigation in `DEPENDENCY_REGISTER.md` section 3a). The only fix npm offers is a downgrade to `@vue/test-utils` 2.4.11, which has not been applied. Accept for development use, or choose another remedy (an `overrides` entry, or replacing the test utility)? |
| Q-024 | Resolved: TSS-001 (PR #1) was merged into `main`; PR #2 now targets `main`. Q-024 can be closed on owner confirmation. |
