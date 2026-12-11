# tests/

Reserved for cross-cutting tests (integration, end-to-end, contract). Unit tests live beside the code they test.

> **Status:** This directory holds only the **dependency-tripwire tests** below. Application tests live beside the code: backend unit and integration tests in `services/api/tests` (pytest), frontend component tests next to the components in `apps/web/src` (Vitest), and end-to-end tests in `apps/web/e2e` (Playwright). Cross-cutting contract tests do not exist yet (see [IMPLEMENTATION_STATUS](../docs/IMPLEMENTATION_STATUS.md)).

## Dependency tripwire tests

`tests/dependency-check/run-tests.sh` tests `.github/scripts/check-dependencies.sh` against fixtures in `tests/dependency-check/fixtures/` (scoped npm paid SDKs, Python paid SDKs in `pyproject.toml` and `uv.lock`, and a clean set). It checks both expected failures and expected passes. The fixtures are deliberately not scanned by the repository-level check. The script is a **partial denylist**, not proof that no paid service is used.
