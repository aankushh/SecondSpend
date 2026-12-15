# Roadmap

> **Status:** Proposed. Phases and dates are planning aids, not commitments.

## Six proposed product phases

1. **Foundation:** repository, documentation, standards, decisions (TSS-001).
2. **Jurisdiction and data model:** verified Ward 70 boundary, authority map, schema and migrations, auth and audit.
3. **Grievance intake and routing:** complaint capture, categorisation, routing to responsible authorities.
4. **Records, finance and legal:** source registry, lawful ingestion of budgets and tenders, RTI drafting aids.
5. **Agents and verification:** orchestrated agents under human approval; ground verification workflow.
6. **Reporting and replication:** evidence-backed reports, improvement plans, onboarding of additional wards.

## Initial 90-day pilot (proposed)

| Days | Focus |
| --- | --- |
| 0-15 | Resolve open decisions (Q-001 to Q-012); verify boundary; legal research kickoff. |
| 16-45 | Schema, auth, audit, and basic grievance intake for the pilot ward (internal users). |
| 46-75 | Authority routing, source registry, first lawfully obtained records, verification workflow. |
| 76-90 | Pilot review: first evidence-backed report, privacy/security review, decision on next phase. |

## Update after TSS-002

- Phase 2 (jurisdiction and data model) now has concrete preconditions from the research: obtain the Ward 70 map and enumeration-block extents (GAP-001, GAP-003), resolve what "Shastri Nagar" means for the pilot (Q-014), and decide how geometry is created and reviewed (Q-013).
- Days 0-15 of the 90-day plan should also include human second review of the TSS-002 findings and legal review of draft RTI questions (Q-020).
- No dates have changed; no commitments are implied.

## Update: cost constraint

All phases are bound by the owner's zero-paid-dependency rule (`DECISION_LOG.md` D-009). Phase 5 (agents) is therefore optional-AI work: it starts only after the VPS capacity is known, uses no commercial LLM API or metered AI service (not even optionally), and every earlier phase must work without it. The TSS-003 application foundation builds and runs locally without paid credentials (see `IMPLEMENTATION_STATUS.md`).

## Update after TSS-004A

- The Ward 70 map was found and read, but is restricted for reuse. Location-based features remain blocked on written permission or published reuse terms (GAP-001, draft request unsent in `GEOGRAPHY_AND_JURISDICTION.md` section 11). The textual EB register (`WARD_70_EB_REGISTER.md`) can support non-geometric scoping in the meantime, after human second review.
- The pilot-scope recommendation (official Ward 70 unit) awaits the owner's explicit decision on Q-014 (not yet approved). No dates or commitments change.

## Update after TSS-004C

- TSS-004B (PR #6) is merged. TSS-004C (PR #7) is under review and research only: road and drain listings from MCD and PWD were read for Ward 70 localities by name. No responsibility is established; routing (phase 3) stays blocked (Q-015). Next preconditions: human review of the name matches and list conflicts, retrieval of the principal DMC Act, and written statements on handover (GAP-018, GAP-023 to GAP-025).

## Update after TSS-004B

- TSS-003 application foundation is merged (PR #4); TSS-004A is merged (PR #5, merge commit `aa162fd2b35d3b80cd062ff9dc6ea0c84ff87fc6`). TSS-004B is **research work**, not application implementation.
- Authority routing (phase 3) stays blocked: no Ward 70 authority-to-asset mapping met the evidence needed (Q-015 open). Next preconditions: human second review of TSS-004A and TSS-004B findings; a human query of the PWD and MCD road lists; retrieval of the principal DMC Act; DJB and DERC area confirmation (GAP-018 to GAP-022).
- Q-014 remains pending owner approval. No dates or commitments change.
