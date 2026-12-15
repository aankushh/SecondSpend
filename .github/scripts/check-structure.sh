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
  docs/GEOGRAPHY_AND_JURISDICTION.md docs/DEPARTMENT_DIRECTORY.md docs/AUTHORITY_RESPONSIBILITY_REGISTER.md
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
  docs/WARD_70_EB_REGISTER.md docs/research-data/ward-70/ward70_locality_rows.csv
  docs/research-data/ward-70/ward70_eb_crossref.csv .github/scripts/check-ward70-register.py
  .github/scripts/check-restricted-map-files.py tests/ward70-register/run-tests.sh
  tests/ward70-register/test_check_ward70_register.py tests/ward70-register/test_check_ward70_road_evidence.py .github/scripts/check-ward70-road-evidence.py docs/research-data/ward-70/ward70_road_evidence.csv tests/ward70-register/test_restricted_map_guard.py
  .github/workflows
)
for p in "${required[@]}"; do
  if [ ! -e "$p" ]; then echo "MISSING: $p"; missing=1; fi
done
# Guard against committed secrets-style files.
if git ls-files | grep -E '(^|/)\.env($|\.)' | grep -vE '(^|/)\.env\.example$' | grep -q .; then
  echo "ERROR: a .env file is tracked"; missing=1
fi
# TSS-004A: Python 3 (standard library only) is mandatory for the register and restricted-map checks.
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 is required for the Ward 70 register and restricted-map checks"; missing=1
else
  python3 .github/scripts/check-restricted-map-files.py || missing=1
  python3 .github/scripts/check-ward70-register.py || missing=1
  python3 .github/scripts/check-ward70-road-evidence.py || missing=1
fi
[ "$missing" -eq 0 ] && echo "Repository structure OK"
exit "$missing"
