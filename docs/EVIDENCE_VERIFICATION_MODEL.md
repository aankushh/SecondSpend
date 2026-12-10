# Evidence and Verification Model

> **Status:** Proposal for architecture review (TSS-002). It refines the A-F evidence classes in `DATA_GOVERNANCE.md` (still pending owner approval, Q-010). Nothing is implemented.

## 1. Principle

An official document establishes **what was recorded officially**. It does not by itself prove that work was done, that the asset exists, or that the recorded figure is correct. The model therefore separates six independent dimensions instead of one "verified" flag.

## 2. The six dimensions

| Dim | Question | Values (proposed) |
| --- | --- | --- |
| A. Source authenticity | Is the source what it claims to be? | `authentic_official` (retrieved from an official host, hash recorded), `authentic_unconfirmed` (official-looking, host not confirmed), `third_party`, `unknown` |
| B. Source type | What kind of thing is it? | `gazette`, `statute`, `government_order`, `official_dataset`, `official_webpage`, `rti_response`, `tender_document`, `financial_record`, `court_record`, `media`, `citizen_submission`, `field_observation`, `ai_extraction` |
| C. Claim supported | What exact claim does it support, and how strongly? | link to a `claim`; `supports`, `weakly_supports`, `contradicts`, `neutral`; plus a scope note (what it does **not** show) |
| D. Independent corroboration | Does a second, independent source agree? | `none`, `same_origin` (not independent), `independent_one`, `independent_multiple` |
| E. Physical verification | Has the ground condition been observed? | `not_attempted`, `observed_consistent`, `observed_inconsistent`, `inconclusive`, with inspector, time, method |
| F. Contradictory evidence | Is there evidence against the claim? | list of linked contradicting items and their dimensions; a claim with unresolved contradictions is shown as `disputed` |

Independence rule: two documents derived from the same underlying record are `same_origin`. Examples: a Gazette notification and a website copy of it; an official table and a news article quoting it.

## 3. Worked example (from this research, not a stored record)

Claim: "Ward 70 is named Shastri Nagar and lies in AC 19 Sadar Bazar."
A: authentic_official (SEC host). B: gazette plus annexure. C: supports, scope is naming and EB membership, not physical boundaries. D: the MCD colony mapping independently lists the ward name; zone only. E: not applicable (administrative fact). F: none found. Status: eligible for human verification, not yet verified.

Counter-example: "Road X was resurfaced" supported by a work order (A authentic, B government order, C supports "work was ordered", **not** "work was done"). Dimension E is `not_attempted`, so the claim "resurfaced" stays unverified.

## 4. Preservation requirements

- Keep the original file unmodified with SHA-256, retrieval timestamp, retrieval URL, HTTP metadata, and retriever identity.
- Store derived text, OCR and extractions as separate, linked records.
- New versions of a document are new records linked to the previous one; none are overwritten.
- Photos: keep originals with their metadata; apply privacy handling (faces, minors, vehicle plates, EXIF location policy) to published derivatives only after policy approval.

## 5. AI-extracted information

AI output (including text extraction and any model summary) is class F in `DATA_GOVERNANCE.md` and carries a `captured` or `parsed` status (not human verified) until a named human reviewer approves it. Reviewers see the source page beside the extraction. Disagreements are preserved, not deleted. Models never set verification status.

## 6. Proposed verification lifecycle

`captured` > `parsed` (machine extraction, not human verified) > `under_review` > `verified_as_recorded` (the document says this) > `corroborated` (D satisfied) > `physically_verified` (E satisfied)

Side states: `disputed` (F unresolved), `superseded` (newer version exists), `rejected` (not authentic or not relevant), `withdrawn`. These match the shared enum in `DATABASE_SCHEMA.md` section 14.

Rules: a state can only advance by a human action that is audited; moving to `verified_as_recorded` requires a second person for claims that appear in a public report (two-person rule, proposed; Q-017); `physically_verified` requires a field inspection record.

## 7. Limitations

- A verified source can still be wrong (for example census-era populations in the 2022 order).
- Absence of evidence in public sources is not evidence of absence; use the gap register (`RESEARCH_GAP_REGISTER.md`).
- Field observations are point-in-time and depend on inspector skill; repeat inspections are encouraged.
- Independence is judged by people and can be wrong; the reasoning is recorded.
- Physical verification can be unsafe or intrusive; inspectors must follow safety and privacy rules (not yet written).
- The model does not decide legal truth or responsibility.

## 8. Open questions

Two-person rule scope (Q-017); definition of "independent" for government sources (Q-018); inspector qualification and safety protocol (Q-019).
