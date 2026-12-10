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
| Q-024 | Resolved: TSS-001 (PR #1) was merged into `main`; PR #2 now targets `main`. Q-024 can be closed on owner confirmation. |
