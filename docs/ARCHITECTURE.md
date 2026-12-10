# Architecture

> **Status:** Proposed initial direction, supplied by the project owner. **Nothing in this document is implemented.** Detailed designs are owned by the architecture lead (ChatGPT) and will be recorded in `DECISION_LOG.md` when approved.

## 1. Approach: modular monolith

A single deployable backend organised into well-bounded modules (jurisdiction, grievances, evidence, finance, legal, reporting, identity, audit). Modules communicate through explicit interfaces and do not read each other's tables directly. Splitting into services is deferred until there is evidence it is needed.

## 2. Technology stack (approved initial direction)

| Layer | Technology |
| --- | --- |
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL, PostGIS, pgvector (only when required) |
| AI | LLM-agnostic design; LangGraph for future orchestration; source-grounded retrieval; structured agent messages |
| Infrastructure | Docker, GitHub Actions, environment-based configuration, automated tests |

No dependency from this list is installed by TSS-001.

## 3. Frontend/backend boundaries

- The frontend only talks to the backend over a versioned HTTP API (`API_SPECIFICATION.md`).
- No business rules, authorisation decisions or direct database access in the frontend.
- Shared types are generated from the API contract, not hand-duplicated (mechanism TBD).
- Backend modules own their data; cross-module access goes through module interfaces.

## 4. Data ingestion architecture (proposed)

1. **Source registry:** every source (document, portal, dataset) is registered with owner, URL, licence/terms and permitted access method.
2. **Acquisition:** only lawful methods (official downloads, APIs, RTI responses, manual upload). Automated collection requires prior approval of the source in the registry. No scraping is performed in TSS-001.
3. **Raw store:** immutable originals with content hash and retrieval timestamp.
4. **Extraction:** parsing/OCR producing structured candidates, flagged as machine-extracted.
5. **Verification:** human review promotes candidates to verified records.
6. **Publication:** only verified records feed reports.

## 5. Future agent orchestration (proposed)

An orchestrator coordinates specialised agents via structured messages, with human approval gates. See `AGENT_ARCHITECTURE.md`. Orchestration framework: LangGraph (initial direction).

## 6. Cross-cutting concerns

Security (`SECURITY.md`), data governance (`DATA_GOVERNANCE.md`), audit history (`DATABASE_SCHEMA.md`), legal review (`LEGAL_FRAMEWORK.md`).

## 7. Open architecture questions

Hosting, auth mechanism, task queue, object storage, LLM provider(s): see `DECISION_LOG.md`.
