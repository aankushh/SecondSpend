# Database Schema (Proposal)

> **Status:** Conceptual proposal only. **No migrations or tables exist.** Names and fields are illustrative and subject to approval by the architecture lead. Target: PostgreSQL with PostGIS.

## 1. Conventions (proposed)

- Primary keys: UUID. Timestamps in UTC (`created_at`, `updated_at`).
- Soft deletion only where retention rules require it.
- Enumerations documented in code and in this file once approved.
- Every table holding evidence or complaints participates in audit history.

## 2. Geographical hierarchy

`country` > `state_ut` > `local_body` (e.g. municipal corporation) > `zone` > `ward` > `locality` (e.g. Shastri Nagar).

Entity `admin_unit`: `id`, `level`, `name`, `code`, `parent_id`, `boundary` (PostGIS geometry, nullable until verified), `boundary_source_id`, `verification_status`, `valid_from`, `valid_to`.

Boundaries are stored only with a linked official source; delimitation changes create new versions rather than overwriting.

## 3. Core entities

| Entity | Purpose |
| --- | --- |
| `user`, `role`, `user_role` | Identity and role-based access |
| `authority` | Government body or department; `parent_id`, jurisdiction link |
| `authority_responsibility` | Maps issue categories to authorities per jurisdiction, with source |
| `complaint` | Citizen-submitted grievance |
| `issue` | Consolidated problem (one issue may group many complaints) |
| `issue_category` | Controlled vocabulary |
| `complaint_event` | Status changes and actions (see audit) |
| `evidence_item` | Photo, document, record, observation |
| `source` | Origin of evidence: publisher, URL, licence, access method |
| `document`, `document_version` | Stored files with content hash and versioning |
| `claim` | A statement extracted or asserted, linked to evidence |
| `claim_evidence` | Many-to-many link with support/contradict relation |
| `budget_item`, `tender`, `expenditure_record` | Public finance records (each with `source_id`) |
| `rti_request` | Drafted/filed requests and responses |
| `report` | Generated report with cited claims |
| `agent_run`, `approval` | Future: agent activity and human approvals |
| `audit_log` | Append-only history |

## 4. Complaint and issue model

- `complaint` has: reporter (nullable for anonymous, policy TBD), location (point + `admin_unit_id`), category, description, status, timestamps.
- Status lifecycle (proposed): `submitted` > `triaged` > `routed` > `acknowledged` > `in_progress` > `resolved` | `closed_unresolved` | `rejected`.
- Many complaints can link to one `issue`; duplicate detection may use pgvector later (only when required).

## 5. Evidence and source models

- `evidence_item.classification` follows `DATA_GOVERNANCE.md` (e.g. official record, verified observation, citizen claim, AI-derived).
- Each item records provenance: `source_id`, `retrieved_at`, `content_hash`, `submitted_by`, `verification_status`, `verified_by`, `verified_at`.
- A `claim` is never shown in a report without at least one linked evidence item.

## 6. Audit history

Append-only `audit_log`: `id`, `actor_id` (user or agent), `actor_type`, `action`, `entity_type`, `entity_id`, `before`, `after`, `occurred_at`, `request_id`. Application roles cannot update or delete rows.

## 7. Relationships (summary)

admin_unit 1—N admin_unit (parent); complaint N—1 admin_unit; complaint N—1 issue; complaint 1—N evidence_item; evidence_item N—1 source; evidence_item 1—N document_version; claim N—M evidence_item; report N—M claim.

## 8. Open questions

Anonymous complaints, retention periods, multilingual text storage, and embedding storage: see `DECISION_LOG.md`.
