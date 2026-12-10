# Data Governance (Proposal)

> **Status:** Proposed policy for approval. Legal requirements (e.g. DPDP Act) are pending research; see `LEGAL_FRAMEWORK.md`. No data has been collected.

## 1. Data provenance

Every record must carry: source, how it was obtained, retrieval date, who obtained it, and a content hash for documents. Records without provenance are not stored as evidence.

## 2. Evidence classification (proposed)

| Class | Meaning |
| --- | --- |
| A. Official record | Obtained from an authoritative government source, source verified |
| B. Official response | RTI reply or formal communication |
| C. Verified observation | Ground observation reviewed by a verifier |
| D. Citizen claim | Unverified submission |
| E. Secondary/media | Published reports, news |
| F. AI-derived | Generated or extracted by a model; never final without human review |

Reports must show the class of each cited item.

## 3. Privacy

Collect the minimum personal data; classify fields; restrict access by role; protect complainant identity by default; no public display of personal data without consent. Compliance obligations are to be confirmed (Q-005).

## 4. Data retention

Retention periods are **undecided** (Q-004). Until approved, no personal data is collected in production. Raw civic documents are retained with versions; deletion procedures must be defined.

## 5. Document versioning

Documents are immutable once stored; changes create a new version linked to the previous one, with hash, timestamp and actor. Superseded versions remain retrievable for audit.

## 6. Human verification

Machine-extracted data and AI-derived content require human verification before being treated as verified. Verifier identity and time are recorded. Disputed items are flagged, not deleted.
