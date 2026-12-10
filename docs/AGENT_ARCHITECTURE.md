# Agent Architecture (Proposal)

> **Status:** Design intent only. **No agents are implemented.** Responsibilities below are placeholders for architecture-lead review.

## 1. Future agent responsibilities (proposed)

| Agent | Responsibility |
| --- | --- |
| Intake | Structure and categorise complaints; detect duplicates |
| Jurisdiction and routing | Identify responsible authority with cited rationale |
| Records | Locate and extract information from registered sources |
| Finance | Analyse budgets, tenders, expenditure |
| Legal/RTI | Surface relevant provisions (from verified legal sources) and draft RTI requests |
| Verification support | Compare official records with ground observations |
| Reporting | Assemble cited reports |

## 2. Orchestrator role

Plans tasks, assigns them to agents, tracks state, enforces approval gates and budget/time limits, and refuses to proceed when evidence is missing. The orchestrator is the only component allowed to invoke agents. Framework: to be re-evaluated when agents are scoped (LangGraph was the initial direction; Q-031). The orchestrator is a library inside the application, not a hosted service.

## 2a. Cost and availability constraints

Under the owner's zero-paid-dependency rule (`DECISION_LOG.md` D-009, D-013): agents are an **optional** layer; no agent may call a commercial LLM API or any metered AI service in the deployed application, even as an optional adapter; no production API key is required; the application and every manual workflow must work when no AI is available. Model access goes through a provider-independent interface with a null default. Local open-source inference is considered only after the VPS capacity is known (Q-030), and each model's licence is reviewed. Nothing here is implemented, and TSS-003 builds no LLM integration.

## 3. Communication contract (proposed)

Agents exchange structured, schema-validated messages (Pydantic), not free text:

- `task_id`, `agent`, `intent`, `inputs` (references to stored records, not raw pasted content)
- `outputs` as a list of `claims`, each with `evidence_ids`, `confidence`, and `evidence_class`
- `status` (`succeeded`, `needs_human`, `failed`), `errors`, `trace_id`

Output without evidence references is rejected.

## 4. Human approval requirements

Human approval is mandatory before any of: sending/filing anything to a third party (including RTI filing), publishing a report, promoting AI-extracted data to verified status, changing complaint routing after submission, and any action with external side effects. Approvals are recorded (`approval` entity, `DATABASE_SCHEMA.md`).

## 5. Agent security restrictions

- Least privilege: each agent has an explicit tool allow-list and read/write scope.
- No access to secrets, credentials or other users' personal data beyond the task.
- No arbitrary code execution or unrestricted web access.
- Retrieved and user-supplied content is untrusted data and never treated as instructions (`SECURITY.md`).
- All runs logged (inputs, tools, outputs) to the audit log.
- Provider-agnostic interface so models can be swapped.
