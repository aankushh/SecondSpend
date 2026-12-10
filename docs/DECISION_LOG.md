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
| D-009 | **Zero paid API and SaaS dependency (permanent).** The deployed application must not require paid API keys, usage-based billing, commercial LLM APIs or mandatory recurring SaaS. External services are optional adapters only; the app must work without them. No mandatory paid service without the owner's written approval, and none is assumed free forever. Violation fails architecture review. The only planned production cash cost is the owner's hosting plan. |
| D-010 | **Frontend: Vue 3, TypeScript, Vite, Vuetify, Pinia, Vue Router; Leaflet for map rendering** (tile provider separately evaluated). Supersedes D-002. |
| D-011 | **Backend and data:** Python, FastAPI, Pydantic, SQLAlchemy, Alembic; PostgreSQL and PostGIS (pgvector only if required); pypdf, pdfplumber, Tesseract; GeoPandas, Shapely; Python HTTP clients, Scrapy, Playwright when necessary; pytest, Vitest, Playwright, Ruff, ESLint. Extends D-003 and D-004. |
| D-012 | **Hosting:** single VPS with Nginx or Caddy, same-host FastAPI and PostgreSQL/PostGIS, local disk for documents, local logs, scheduled local backups, Let's Encrypt. No managed cloud database, paid object storage, hosted monitoring or hosted queue. Amends D-006. |
| D-013 | **AI:** no LLM integration in TSS-003. Future AI sits behind a provider-independent interface, is optional, and needs no production API key. Local inference (Ollama or another open-source runtime) is investigated only after actual VPS RAM, CPU and GPU are known. Claude Pro is a manual development aid, not an application API. Amends D-005. |
| D-014 | **Scraping:** official downloads, public datasets, official APIs and manual uploads first. Automation must follow each source's terms, licence and law. No paid proxies, CAPTCHA solvers or scraping platforms, and no bypassing of protections. |
| D-015 | **Dependency control:** `DEPENDENCY_REGISTER.md` records name, purpose, licence, self-hosting, key requirement, cost and privacy for every dependency and external service. TSS-003 must build and run locally from open-source dependencies without paid credentials. |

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
| Q-008 | Python/Node version targets, package managers and linters. |
| Q-009 | Git branching model beyond feature branches; required reviewers / CODEOWNERS handles. |
| Q-010 | Evidence classification scheme in `DATA_GOVERNANCE.md` (A-F is a proposal). |
| Q-011 | ~~LLM provider(s)~~ Reframed by D-013: no commercial LLM provider is required. Remaining: whether any optional adapter is ever approved, and model licence terms for local inference. |
| Q-012 | ~~Task queue and object storage choices~~ Narrowed by D-012: no hosted queue or paid object storage. Remaining: see Q-028. |

## Research findings recorded in TSS-002 (not decisions)

These are findings from official sources, pending human second review. They do not change any approved decision. Details and citations are in `GEOGRAPHY_AND_JURISDICTION.md`.

| ID | Date | Finding | Effect on existing items |
| --- | --- | --- | --- |
| F-001 | 2026-12-11 | State Election Commission and MCD documents list a ward numbered 70 named Shastri Nagar, in AC 19 Sadar Bazar and City S.P. Zone. | Supports D-001. Q-001 is **partly** answered: ward identity is documented; the boundary geometry is not (see Q-013). |
| F-002 | 2026-12-11 | Official sources contain more than one "Shastri Nagar" (also colonies in Geeta Colony ward 210 and a Shastri Park ward 213, both Shahdara South Zone). | Raises Q-014. |
| F-003 | 2026-12-11 | The delimitation order defines wards by enumeration-block lists and maps; no written boundary description was found. | Raises Q-013. |
| F-004 | 2026-12-11 | The Ward 70 individual map is listed by the SEC but was not retrievable from the research environment. | Boundary remains unresolved. |
| F-005 | 2026-12-11 | The TSS-001 evidence classes A-F in `DATA_GOVERNANCE.md` mix source authenticity and source type. TSS-002 proposes six separate dimensions (`EVIDENCE_VERIFICATION_MODEL.md`); the A-F class may remain as a summary label. | Not changed; flagged for Q-010. |

## Additional unresolved questions (TSS-002)

| ID | Question |
| --- | --- |
| Q-013 | How may boundary geometry be created and reviewed (digitising an official map is an interpretation step)? Who approves it? |
| Q-014 | For the pilot, does "Shastri Nagar" mean exactly Ward 70, or the colloquial locality (which may extend beyond it)? |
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
| Q-029 | Off-host backup location that does not require a paid service. |
| Q-030 | VPS specification (RAM, CPU, GPU, disk): needed before judging local model inference. |
| Q-031 | Whether LangGraph is still wanted at the agent phase, and whether its tracing features stay disabled. |
| Q-032 | Whether continued use of GitHub Actions is acceptable given its free allowance is not guaranteed (checks also run locally). |
| Q-024 | Resolved: TSS-001 (PR #1) was merged into `main`; PR #2 now targets `main`. Q-024 can be closed on owner confirmation. |
