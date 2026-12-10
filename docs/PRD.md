# Product Requirements Document (PRD)

> **Status:** Proposed draft. No requirement below is implemented. Priorities are initial proposals for owner approval.

## 1. Product requirements summary

The Second Spend collects civic grievances, links them to responsible authorities and official records, and generates evidence-backed reports. The pilot covers Shastri Nagar (MCD Ward 70, unverified; see `DECISION_LOG.md` Q-001).

## 2. User roles (proposed)

| Role | Description |
| --- | --- |
| Citizen | Submits and tracks grievances; supplies evidence. |
| Verifier | Reviews evidence and ground-truth observations. |
| Representative office | Elected representative or staff; views aggregated issues and reports. |
| Official | Government user who responds to routed issues (future). |
| Analyst | Reviews records, budgets and tenders. |
| Administrator | Manages users, jurisdictions, configuration. |

## 3. Functional modules (proposed)

| ID | Module | Summary |
| --- | --- | --- |
| M1 | Jurisdiction | Administrative hierarchy and verified boundaries. |
| M2 | Grievance intake | Capture, categorise and deduplicate complaints. |
| M3 | Authority routing | Map issues to responsible departments. |
| M4 | Records and evidence | Store sources, documents, versions, provenance. |
| M5 | Public finance | Budgets, tenders, expenditure analysis. |
| M6 | Legal and RTI assistance | Applicable law information and RTI drafting aids. |
| M7 | Ground verification | Compare official records with verified conditions. |
| M8 | Agents and orchestration | Specialised AI agents under human approval. |
| M9 | Reporting | Evidence-backed reports and improvement plans. |
| M10 | Administration, audit, security | Roles, audit history, access control. |

## 4. Priorities

- **P0 (pilot-critical):** M1 verified jurisdiction; M2 grievance intake; M4 evidence and provenance model; M10 authentication, roles, audit log.
- **P1:** M3 routing; M5 budget/tender ingestion from lawful sources; M6 RTI drafting aid; M7 ground verification workflow; M9 basic reports.
- **P2:** M8 multi-agent orchestration; cross-ward comparison; public dashboards; multilingual support (languages TBD).

## 5. Initial acceptance criteria

1. Every stored fact links to at least one source record with a retrieval date and evidence class.
2. Ward boundaries are loaded only from a source documented in the decision log.
3. No outbound communication occurs without a recorded human approval.
4. Every state change on a complaint is written to an audit history.
5. Personal data fields are classified and have a stated retention rule.
6. AI-generated text is labelled as such and cites its sources.
7. Automated tests cover each P0 module before release.

## 6. Non-functional requirements (proposed)

Auditability, privacy, accessibility, English plus Hindi support to be confirmed (Q-006), reasonable performance on low-bandwidth mobile devices.

## 7. Open questions

Tracked in `DECISION_LOG.md`.
