#!/usr/bin/env bash
# Verifies the required repository structure exists.
set -u
missing=0
required=(
  README.md CONTRIBUTING.md .gitignore .editorconfig .env.example
  docs/PROJECT_CHARTER.md docs/PRD.md docs/ARCHITECTURE.md docs/DATABASE_SCHEMA.md
  docs/API_SPECIFICATION.md docs/AGENT_ARCHITECTURE.md docs/DATA_GOVERNANCE.md
  docs/SECURITY.md docs/LEGAL_FRAMEWORK.md docs/DECISION_LOG.md
  docs/IMPLEMENTATION_STATUS.md docs/ROADMAP.md
  docs/GEOGRAPHY_AND_JURISDICTION.md docs/DEPARTMENT_DIRECTORY.md
  docs/GOVERNMENT_SOURCE_REGISTER.md docs/CIVIC_ISSUE_TAXONOMY.md
  docs/EVIDENCE_VERIFICATION_MODEL.md docs/RESEARCH_GAP_REGISTER.md
  docs/DEPENDENCY_REGISTER.md .github/scripts/check-dependencies.sh
  tests/dependency-check/run-tests.sh
  apps/README.md services/README.md agents/README.md packages/README.md
  infrastructure/docker/README.md infrastructure/database/README.md
  infrastructure/monitoring/README.md tests/README.md
  apps/web/README.md apps/web/package.json apps/web/package-lock.json apps/web/src/main.ts
  services/api/README.md services/api/pyproject.toml services/api/uv.lock services/api/app/main.py
  infrastructure/docker/compose.yaml infrastructure/docker/.env.example infrastructure/database/init/01-postgis.sql
  .github/workflows
)
for p in "${required[@]}"; do
  if [ ! -e "$p" ]; then echo "MISSING: $p"; missing=1; fi
done
# Guard against committed secrets-style files.
if git ls-files | grep -E '(^|/)\.env($|\.)' | grep -vE '(^|/)\.env\.example$' | grep -q .; then
  echo "ERROR: a .env file is tracked"; missing=1
fi
[ "$missing" -eq 0 ] && echo "Repository structure OK"
exit "$missing"
