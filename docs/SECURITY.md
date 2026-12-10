# Security (Proposal)

> **Status:** Security requirements for future implementation. **No controls are implemented yet.** To report a vulnerability in this repository, contact the project owner privately (do not open a public issue).

## 1. Authentication

Mechanism undecided (Q-002). Requirements: strong credentials, MFA for privileged roles, session expiry, no credentials in URLs.

## 2. Authorisation and role-based access

Deny by default. Roles per `PRD.md`. Checks enforced server-side on every request and, for object access, per object. Role changes are audited.

## 3. Secrets management

- No secrets in Git. `.env` is ignored; `.env.example` holds placeholders only.
- Production secrets live on the VPS itself (for example a root-owned environment file with restricted permissions, or a self-hosted open-source secret tool, choice TBD). A paid managed secret store is not assumed (D-009). The application needs no paid API keys, so the secret set stays small: database credentials, session/signing keys, and any optional adapter configuration.
- Rotate on suspected exposure; CI should include secret scanning once the backend exists.

## 4. Audit logging

Append-only logging of authentication events, authorisation failures, data changes, approvals and agent runs. Logs must not contain secrets or unnecessary personal data.

## 5. Secure document handling

Validate type and size, store outside web root, hash on ingest, scan for malware before processing, strip or review metadata (e.g. EXIF location) per privacy policy, serve via authorised, expiring URLs.

## 6. AI prompt-injection considerations

- All external content (documents, web pages, complaints) is untrusted data.
- Models never receive credentials; tools are allow-listed and least-privilege.
- Structured outputs validated against schemas; unsupported claims rejected.
- High-impact actions require human approval regardless of model output.
- Log prompts, retrieved sources and tool calls for review.

## 7. Dependency and supply chain

Add dependencies deliberately; pin versions; review before adoption; enable automated vulnerability alerts.
