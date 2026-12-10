# Architecture

> **Status:** Proposed initial direction, supplied by the project owner and **revised on 2026-12-11** to follow the owner's *Zero Paid API and SaaS Dependency* rule (`DECISION_LOG.md` D-009 to D-014). **Nothing in this document is implemented.** Detailed designs are owned by the architecture lead (ChatGPT) and will be recorded in `DECISION_LOG.md` when approved.

## 0. Cost constraint (permanent)

The owner can pay for project hosting only. The deployed application therefore must not require paid API keys, pay-per-token LLM usage, paid scraping, OCR, geocoding or map APIs, paid email/SMS, paid cloud databases or object storage, or any mandatory recurring SaaS. External services may exist only as **optional adapters**, and the application must keep working when they are unavailable. A mandatory paid service without the owner's written approval fails architecture review. Every dependency is recorded in `DEPENDENCY_REGISTER.md`. The owner's Claude Pro subscription is a manual development aid, not an application API.

Acceptance criterion: TSS-003 must build and run locally from open-source dependencies without any paid API credentials.

## 1. Approach: modular monolith

A single deployable backend organised into well-bounded modules (jurisdiction, grievances, evidence, finance, legal, reporting, identity, audit). Modules communicate through explicit interfaces and do not read each other's tables directly. Splitting into services is deferred until there is evidence it is needed.

## 2. Technology stack (approved initial direction)

| Layer | Technology |
| --- | --- |
| Frontend | Vue 3, TypeScript, Vite, Vuetify, Pinia, Vue Router; Leaflet for map rendering only (tile provider undecided, Q-026) |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy, Alembic |
| Database | PostgreSQL, PostGIS; pgvector only if required and only with locally produced embeddings |
| Document processing | pypdf, pdfplumber, Tesseract OCR |
| Geospatial | GeoPandas, Shapely |
| Data acquisition | Python HTTP clients; Scrapy and Playwright only where a source's terms permit and manual or official routes are unsuitable |
| Testing and quality | pytest, Vitest, Playwright, Ruff, ESLint |
| AI | Optional and provider-independent; no LLM integration planned for TSS-003; local open-source inference investigated later; source-grounded retrieval; structured agent messages; LangGraph to be re-evaluated at the agent phase |
| Infrastructure | Single VPS; Nginx or Caddy; Let's Encrypt; environment-based configuration; automated tests. Docker Engine optional; GitHub Actions for development checks only |

This list supersedes the original React-based list (D-002 amended). It is a proposal for the architecture review. No dependency from it is installed yet. Licences, costs and privacy notes are in `DEPENDENCY_REGISTER.md`.

## 2a. Hosting model (single VPS)

- Nginx or Caddy serves the built Vue app and reverse-proxies FastAPI on the same host.
- PostgreSQL/PostGIS runs on the same host initially.
- Uploaded and retrieved documents live on persistent local disk (preserved originals are insert-only; see `DATABASE_SCHEMA.md`).
- Logs are local. Backups are scheduled database and document backups to local disk; an off-host backup location is undecided and must not be a mandatory paid service (Q-029).
- HTTPS uses Let's Encrypt.
- Excluded: managed cloud databases, paid object storage, hosted monitoring, hosted queues. Background work uses a PostgreSQL-backed job table or a local scheduler (Q-028).
- Capacity (RAM, CPU, GPU, disk) of the VPS is **not yet known**. It governs whether any local model can run (Q-030).

## 2b. Optional-adapter principle

Anything that could cost money or depend on a vendor sits behind an internal interface with a null or local default: AI inference, map tiles, geocoding, email, off-host backup. If an adapter is missing or fails, the feature degrades and the rest of the application works. Adapters are off by default and need no key to build, test or run locally.

## 3. Frontend/backend boundaries

- The frontend only talks to the backend over a versioned HTTP API (`API_SPECIFICATION.md`).
- No business rules, authorisation decisions or direct database access in the frontend.
- Shared types are generated from the API contract, not hand-duplicated (mechanism TBD).
- Backend modules own their data; cross-module access goes through module interfaces.

## 4. Data ingestion architecture (proposed)

1. **Source registry:** every source (document, portal, dataset) is registered with owner, URL, licence/terms and permitted access method.
2. **Acquisition:** only lawful methods, in this order of preference: official downloads, public datasets, official APIs, RTI responses, manual upload. Automated collection (Scrapy, Playwright) requires prior approval of the source in the registry and a recorded review of its terms, licence and access restrictions. Protections are never bypassed. Paid proxy networks, paid CAPTCHA solvers and paid scraping platforms are not used. No scraping has been performed.
3. **Raw store:** immutable originals with content hash and retrieval timestamp.
4. **Extraction:** parsing/OCR producing structured candidates, flagged as machine-extracted.
5. **Verification:** human review promotes candidates to verified records.
6. **Publication:** only verified records feed reports.

## 5. Future agent orchestration (proposed)

An orchestrator coordinates specialised agents via structured messages, with human approval gates. See `AGENT_ARCHITECTURE.md`. Agents are an optional layer: every feature must be usable manually without them. No LLM integration is built in TSS-003, and no commercial LLM API is ever a required dependency. Orchestration library (LangGraph was the initial direction) is to be re-evaluated when agents are scoped (Q-031).

## 6. Cross-cutting concerns

Security (`SECURITY.md`), data governance (`DATA_GOVERNANCE.md`), audit history (`DATABASE_SCHEMA.md`), legal review (`LEGAL_FRAMEWORK.md`).

## 7. Open architecture questions

VPS size, auth mechanism, background job approach, map tile provider, off-host backup, local-inference feasibility: see `DECISION_LOG.md` (Q-002, Q-026 to Q-031).
