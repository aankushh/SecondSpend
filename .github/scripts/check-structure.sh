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
  docs/WARD_70_EB_REGISTER.md docs/research-data/ward-70/ward70_locality_rows.csv
  docs/research-data/ward-70/ward70_eb_crossref.csv .github/scripts/check-ward70-register.py
  .github/workflows
)
for p in "${required[@]}"; do
  if [ ! -e "$p" ]; then echo "MISSING: $p"; missing=1; fi
done
# Guard against committed secrets-style files.
if git ls-files | grep -E '(^|/)\.env($|\.)' | grep -vE '(^|/)\.env\.example$' | grep -q .; then
  echo "ERROR: a .env file is tracked"; missing=1
fi
# TSS-004A: restricted government map material must never be committed (SRC-005 restriction notice).
if git ls-files | grep -iE '\.(pdf|geojson|gpkg|shp|shx|dbf|kml|kmz|png|jpe?g|tif{1,2})$' | grep -iE 'ward|shastri|annexure|delimitation|fdo_final|ac_19' | grep -q .; then
  echo "ERROR: a ward map/PDF/geodata/image file appears to be tracked (see GOVERNMENT_SOURCE_REGISTER.md section 2b)"; missing=1
fi
if [ -x "$(command -v python3)" ]; then python3 .github/scripts/check-ward70-register.py || missing=1; fi
[ "$missing" -eq 0 ] && echo "Repository structure OK"
exit "$missing"
