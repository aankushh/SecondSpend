# The Second Spend

An AI-assisted civic intelligence and governance platform, in early foundation stage.

> **Project status:** TSS-001 (foundation), TSS-002 (Shastri Nagar civic data research), TSS-003 (zero-cost rules and application foundation) and TSS-004A (Ward 70 geographic evidence) are merged; TSS-004B (authority and responsibility research, PR #6) is merged; TSS-004C (road and drain responsibility evidence, PR #7) is under review. **No automated routing is implemented**, and no Ward 70 asset-level responsibility is established. TSS-002's research findings remain **subject to human second review** and are not fully verified. The **TSS-003 application foundation** (health endpoints, dashboard shell, local PostGIS stack) is merged; it has no civic functionality. A zero-paid-dependency rule governs everything (see [DEPENDENCY_REGISTER](docs/DEPENDENCY_REGISTER.md)). There is no authentication, domain endpoint, civic database table, AI agent, ingested government dataset or filed RTI. Everything described as architecture or capability below is **proposed**, not implemented. The research documents record what official sources say and what remains **unresolved**: Ward 70's boundary geometry, streets and most authority responsibilities are **not** established, and no research fact has yet had human second review. See [IMPLEMENTATION_STATUS](docs/IMPLEMENTATION_STATUS.md).

## What it is

The Second Spend aims to help citizens, elected representatives and government institutions collect and investigate civic grievances, identify responsible departments, verify government records, analyse public budgets and tenders, understand applicable law and RTI procedure, and compare official records with independently verified conditions on the ground.

## Why

Public money is spent and public services are delivered through records that are hard to find, hard to compare and hard to check against reality. The aim is evidence-backed, traceable civic information that anyone can inspect.

## Pilot

Shastri Nagar, Delhi (MCD Ward 70, as stated by the project owner). The ward boundary is **not yet verified** against official records and must be before any jurisdiction-based feature is built. The long-term goal is reusable infrastructure for other wards, municipalities and districts.

## Intended users

Citizens and resident groups, elected representatives and their offices, government officials, and researchers or journalists. See [PRD](docs/PRD.md).

## Proposed core capabilities

- Grievance intake and routing to responsible authorities
- Source-grounded records and evidence management
- Budget, tender and expenditure analysis
- Legal and RTI information and drafting aids
- Ground-truth verification
- Coordinated AI agents under human approval
- Evidence-backed reports and improvement plans

## Proposed architecture

Modular monolith on a single VPS: Vue 3/TypeScript/Vite/Vuetify frontend; Python/FastAPI/Pydantic/SQLAlchemy backend; PostgreSQL with PostGIS; open-source document processing (pypdf, pdfplumber, Tesseract) and geospatial tools (Shapely, GeoPandas). **Zero paid API and SaaS dependency**: the application must run without paid keys or commercial AI services, and any AI is optional, provider-independent and local or self-hosted only (never a commercial or metered AI service). See [DEPENDENCY_REGISTER](docs/DEPENDENCY_REGISTER.md). Details in [ARCHITECTURE](docs/ARCHITECTURE.md).

## Repository structure

```text
apps/            User-facing apps (apps/web: Vue dashboard shell)
services/        Backend (services/api: FastAPI foundation)
agents/          Future AI agents
packages/        Future shared libraries
infrastructure/  Local Docker stack and database init (no production setup)
tests/           Cross-cutting tests
docs/            Project documentation
.github/         CI workflows and scripts
```

## Run locally

Needs Docker with Compose. From the repository root:

```bash
cp infrastructure/docker/.env.example infrastructure/docker/.env   # then set SS_DB_PASSWORD
docker compose -f infrastructure/docker/compose.yaml --env-file infrastructure/docker/.env up --build
```

Open `http://127.0.0.1:5173`. The Overview page shows real API, PostgreSQL and PostGIS status. Ports, variables, running without Docker and all checks are in [infrastructure/docker](infrastructure/docker/README.md), [apps/web](apps/web/README.md) and [services/api](services/api/README.md). No paid API key or account is needed.

## Documentation

[Charter](docs/PROJECT_CHARTER.md) · [PRD](docs/PRD.md) · [Architecture](docs/ARCHITECTURE.md) · [Database](docs/DATABASE_SCHEMA.md) · [API](docs/API_SPECIFICATION.md) · [Agents](docs/AGENT_ARCHITECTURE.md) · [Data governance](docs/DATA_GOVERNANCE.md) · [Security](docs/SECURITY.md) · [Legal](docs/LEGAL_FRAMEWORK.md) · [Decisions](docs/DECISION_LOG.md) · [Status](docs/IMPLEMENTATION_STATUS.md) · [Roadmap](docs/ROADMAP.md)

Research (TSS-002, merged; findings subject to human second review, not fully verified): [Geography](docs/GEOGRAPHY_AND_JURISDICTION.md) · [Departments](docs/DEPARTMENT_DIRECTORY.md) · [Sources](docs/GOVERNMENT_SOURCE_REGISTER.md) · [Issue taxonomy](docs/CIVIC_ISSUE_TAXONOMY.md) · [Evidence model](docs/EVIDENCE_VERIFICATION_MODEL.md) · [Gap register](docs/RESEARCH_GAP_REGISTER.md)

## Roadmap

Six proposed phases and a 90-day pilot plan are in [ROADMAP](docs/ROADMAP.md).

## Engineering principles

1. Evidence integrity, privacy and maintainability before speed.
2. Every claim traceable to a source; no invented records.
3. Humans approve consequential and external actions.
4. Document decisions; separate proposed from implemented.
5. Small dependencies, deliberately chosen.
6. Tested, reviewed changes only; no secrets in Git.

See [CONTRIBUTING](CONTRIBUTING.md).
