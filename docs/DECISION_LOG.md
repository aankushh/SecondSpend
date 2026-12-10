# Decision Log

Decisions are recorded here. Only the project owner and architecture lead approve decisions. Engineering must not alter major decisions unilaterally.

## Approved decisions

| ID | Date | Decision | Source |
| --- | --- | --- | --- |
| D-001 | 2026-12-11 | Initial pilot: Shastri Nagar, Delhi, MCD Ward 70, subject to boundary verification (Q-001). | TSS-001 assignment |
| D-002 | 2026-12-11 | Initial frontend direction: React, TypeScript, Vite. | TSS-001 assignment |
| D-003 | 2026-12-11 | Initial backend direction: Python, FastAPI, Pydantic. | TSS-001 assignment |
| D-004 | 2026-12-11 | Initial data direction: PostgreSQL, PostGIS, pgvector when required. | TSS-001 assignment |
| D-005 | 2026-12-11 | AI: LLM-agnostic; LangGraph for future orchestration; source-grounded retrieval; structured agent communication. | TSS-001 assignment |
| D-006 | 2026-12-11 | Infrastructure: Docker, GitHub Actions, environment-based configuration, automated testing. | TSS-001 assignment |
| D-007 | 2026-12-11 | Architecture style: modular monolith (as listed in the assignment's ARCHITECTURE.md scope). | TSS-001 assignment |
| D-008 | 2026-12-11 | Work on feature branches; no direct pushes to `main`; changes land via pull request. | TSS-001 assignment |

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
| Q-011 | LLM provider(s) and data-handling terms. |
| Q-012 | Task queue and object storage choices. |
