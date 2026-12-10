# Project Charter

> **Status:** Proposed. Content here is the initial charter supplied by the project owner and awaits formal approval. Nothing described here is implemented.

## Vision

Reusable civic intelligence infrastructure that lets citizens, elected representatives and government institutions see what public money was meant to do, what it actually did, and what conditions on the ground are, using evidence anyone can inspect.

## Mission

Help citizens, elected representatives and government institutions to:

- Collect and investigate civic grievances.
- Identify the responsible government departments.
- Search and verify government records.
- Analyse public budgets, tenders and expenditure.
- Understand applicable laws and RTI procedures.
- Coordinate specialised AI agents under human oversight.
- Compare official records with independently verified ground conditions.
- Produce evidence-backed reports and actionable improvement plans.

## Product objectives

1. Make every claim in every output traceable to a source and an evidence class.
2. Route grievances to the correct authority, with the routing logic explainable.
3. Make public expenditure and procurement data searchable and comparable.
4. Reduce the effort needed to prepare a lawful RTI request or escalation.
5. Build for reuse: a ward is configuration and data, not a code fork.

## Pilot geography

- **Shastri Nagar, Delhi, MCD Ward 70** (as stated by the project owner).
- The administrative boundary and ward identity are **unverified**. They must be independently verified against official records (for example the State Election Commission / MCD delimitation orders) before any jurisdiction-based functionality is built. See `DECISION_LOG.md` Q-001.

## Target users

Citizens and resident groups; elected representatives and their offices; government officials; civic researchers, journalists and auditors. Roles are detailed in `PRD.md`.

## Core principles

1. **Evidence integrity first.** No output without provenance; no fabricated records.
2. **Human accountability.** AI proposes, humans approve anything consequential or external.
3. **Privacy by design.** Collect the minimum; protect complainants.
4. **Neutrality.** Present records and evidence, not accusations. Distinguish fact, claim and inference.
5. **Reusability.** Jurisdiction-agnostic core.
6. **Maintainability.** Documented decisions, tested code, simple architecture.
7. **Honesty about status.** Documentation separates proposed from implemented.

## Out-of-scope functionality

- Any automated filing, sending or publishing to third parties without explicit human approval.
- Legal advice; the platform provides information and drafting aids only.
- Unauthorised access to, or scraping against the terms of, government systems.
- Public naming of individuals as wrongdoers.
- Payments, trading or financial advice.
- Anything beyond the pilot geography until the pilot is reviewed.
