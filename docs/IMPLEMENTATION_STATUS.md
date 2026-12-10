# Implementation Status

Last updated: 2026-12-11 (TSS-002)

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

## Milestone: TSS-003 (planned) and the zero-cost architecture rules

**State:** The owner's *Zero Paid API and SaaS Dependency* rule was recorded as D-009 to D-015 and the architecture documents were revised (branch `feature/TSS-003-zero-cost-architecture`, documentation only).

| Item | Status |
| --- | --- |
| Dependency register | Drafted (`DEPENDENCY_REGISTER.md`); licences of npm and PyPI packages checked against registry metadata on 2026-12-11; non-package software licences are "expected" and must be checked at adoption |
| Architecture and decision log updated to the Vue-based stack, single-VPS hosting, optional-AI policy | Drafted, pending architecture review |
| Dependency tripwire check in CI | Added (denylist of known paid-service packages in manifests; not a full review) |
| TSS-003 implementation | **Not started.** No frontend, backend, migrations or LLM integration exists |
| TSS-003 acceptance criterion | Must build and run locally from open-source dependencies without paid API credentials |
