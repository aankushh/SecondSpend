# Contributing

Applies to all contributors, human or AI. Correctness, evidence integrity, privacy and maintainability take priority over speed. Major product or architecture decisions belong to the project owner and architecture lead: if one is missing, add a question to [DECISION_LOG](docs/DECISION_LOG.md) instead of deciding.

## Naming conventions

- Directories and Markdown files in `docs/`: existing names are `UPPER_SNAKE.md`; all other directories `lower-kebab-case`.
- Python: `snake_case` modules and functions, `PascalCase` classes.
- TypeScript: `PascalCase` components and types, `camelCase` variables.
- Database tables and API JSON fields: `snake_case`. URL paths: `kebab-case`.

## Markdown standards

- ATX headings (`#`), one H1 per file, fenced code blocks with a language.
- Relative links between documents; wrap lines logically, no trailing spaces.
- Docs must say whether a feature is **proposed** or **implemented**. Rules are enforced by `.markdownlint.json` in CI.

## Git branching

- `main` is protected by convention: no direct pushes.
- Branches: `feature/TSS-NNN-short-description`, `fix/TSS-NNN-...`, `docs/TSS-NNN-...`.
- Changes land through pull requests.

## Commit messages

Conventional Commits with the ticket: `type(scope): summary (TSS-NNN)`. Types: `feat`, `fix`, `docs`, `chore`, `test`, `refactor`, `ci`. Imperative mood, summary under 72 characters.

## Environment variables

Prefix `SS_`, upper snake case (`SS_DB_HOST`). Add every new variable to `.env.example` with a placeholder value and comment.

## Dependencies and cost

The project has a permanent **zero paid API and SaaS dependency** rule (`docs/DECISION_LOG.md` D-009). Do not add a dependency or external service without adding its entry to [DEPENDENCY_REGISTER](docs/DEPENDENCY_REGISTER.md) in the same pull request (licence, self-hosting, key requirement, cost, privacy). Never add a package or service that needs a paid key, usage-based billing, metering or a recurring subscription, and never add a commercial LLM API, even as an optional adapter. There is no reviewer or engineering exception; only the project owner explicitly changing D-009 could create one. Optional adapters are allowed only if local, self-hosted or genuinely free (no billing path), off by default, and the application and its tests must run without them. Do not use paid proxies, CAPTCHA solvers or scraping platforms, and do not bypass access protections.

## Secrets

Never commit credentials, keys, tokens, personal data or raw uploaded evidence. `.env` is git-ignored. If a secret is committed, treat it as compromised: rotate it and tell the project owner.

## Code ownership and review

- Every pull request needs at least one review from the project owner or architecture lead before merge.
- A `CODEOWNERS` file will be added once reviewer handles are confirmed (Q-009).
- Reviewers check correctness, tests, security, privacy and consistency with the decision log.

## Documentation updates

A change that alters behaviour, architecture, data or process must update the relevant `docs/` file in the same pull request, including [IMPLEMENTATION_STATUS](docs/IMPLEMENTATION_STATUS.md) and, where relevant, the decision log.

## Local checks

```bash
bash .github/scripts/check-structure.sh
bash tests/dependency-check/run-tests.sh
bash .github/scripts/check-dependencies.sh
npx --yes markdownlint-cli2@0.13.0 "**/*.md"
(cd services/api && uv run ruff check . && uv run ruff format --check . && uv run pytest)
(cd apps/web && npm ci && npm run lint && npm run typecheck && npm test && npm run build)
```

Integration tests and end-to-end tests need the local stack; see `infrastructure/docker/README.md`.
