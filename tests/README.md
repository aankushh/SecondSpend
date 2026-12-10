# tests/

Reserved for cross-cutting tests (integration, end-to-end, contract). Unit tests live beside the code they test.

> **Status:** Application unit, integration and end-to-end tests **do not exist yet**, because there is no application code (see [IMPLEMENTATION_STATUS](../docs/IMPLEMENTATION_STATUS.md)). The only tests that exist are the **dependency-tripwire tests** described below, which are implemented and run in CI.

## Dependency tripwire tests

`tests/dependency-check/run-tests.sh` tests `.github/scripts/check-dependencies.sh` against fixtures in `tests/dependency-check/fixtures/` (scoped npm paid SDKs, Python paid SDKs in `pyproject.toml` and `uv.lock`, and a clean set). It checks both expected failures and expected passes. The fixtures are deliberately not scanned by the repository-level check. The script is a **partial denylist**, not proof that no paid service is used.
