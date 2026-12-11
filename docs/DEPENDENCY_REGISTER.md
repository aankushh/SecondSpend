# Dependency and External Service Register

> **Status:** Proposal register under the owner's **Zero Paid API and SaaS Dependency** rule (`DECISION_LOG.md` D-009). **The packages marked "TSS-003" below are installed** in `apps/web` and `services/api` (versions pinned in `package-lock.json` and `uv.lock`); everything else is still proposed. Every new dependency or external service must be added here in the same pull request that introduces it.

## 1. The rule (summary)

The application must **never** use paid API keys, commercial LLM APIs, metered AI services or paid SaaS integrations, **not even as optional adapters**. The owner's rule is absolute and permanent. An exception exists only if the project owner explicitly changes this rule by recording a new decision in this log; engineering and reviewers cannot grant one.

- **Never allowed in the application**, required or optional: paid API keys; commercial LLM APIs (OpenAI, Anthropic, Google Gemini and others); metered or pay-per-use AI services; paid SaaS integrations of any kind (hosted monitoring, error tracking, analytics, email/SMS, geocoding, maps, OCR, scraping, proxies, CAPTCHA solving, databases, object storage, queues).
- **Allowed as optional adapters:** local or self-hosted software, or a service that is genuinely free. "Genuinely free" means no payment method is attached, there is no usage-based or overage billing path, and no key or account exists that could be billed. A free tier of a metered service does **not** qualify, because it can start charging.
- Every adapter is off by default, needs no key to build, test or run, and the application works without it.
- A mandatory or optional paid service **fails architecture review**. There is no approval route other than the owner explicitly changing the rule.
- Free tiers and trials are never assumed to stay free. The owner's Claude Pro subscription is a manual development aid, not an application API entitlement.

## 1a. Cost assumptions

**Two different things must not be confused:** hosting infrastructure costs and paid external services.

**Hosting infrastructure costs (the owner's decision).** The owner's hosting plan is the only planned production expense. A small set of costs belongs to running that VPS itself. Each needs the owner's **explicit approval before it is incurred**, and none is budgeted:

- domain registration and renewal;
- VPS disk expansion;
- VPS bandwidth or traffic overage;
- host-native backups or snapshots of the VPS, where the hosting provider charges for them;
- a VPS plan upgrade (for example more RAM for a local model), which counts as hosting cost, not as a dependency cost.

These are costs of the machine the application runs on. They are not application dependencies, and approving one does not approve any external service.

**Paid external services (prohibited, no exception).** The following remain prohibited **even when the hosting provider sells them as add-ons** or bundles them into a plan: paid managed databases, hosted monitoring, paid object storage, hosted queues, external paid backup services, and any other paid or metered service the application would call or depend on. Buying the hosting plan does not make an add-on of this kind permissible. Only the owner explicitly changing D-009 could change that (`DECISION_LOG.md`).

**Off-host backups** must use a genuinely free or self-hosted solution (for example a second machine the owner already controls, or free storage with no billing path). A paid backup service, including a hosting add-on, is excluded. This matches Q-029.

**No free trial or free quota is assumed permanent.** This covers free tiers of any service, free CI minutes, free certificates' rate limits, free map tiles and free hosting credits. Anything that depends on one is optional, replaceable and documented as such.

## 2. Record format

| Field | Meaning |
| --- | --- |
| Licence | Licence identifier. "Verified (licence file)" = read from the project's own licence file on 2026-12-11. "Checked" = read from package registry metadata on 2026-12-11 (not the licence file). "Verified (licence file)" also applies to TSS-003 packages whose upstream licence file was read on 2026-12-11. "Expected" = recalled, **must be checked against the project's own licence file before adoption** |
| Self-host | Can run on the project's own host without a vendor account |
| API key | Whether a key or account is needed |
| Cost | Recurring or usage-based cost |
| Privacy | Data leaving the host, telemetry, other implications |
| Role | Mandatory (runtime), Dev (build/test only), Optional adapter (local, self-hosted or genuinely free only), or Future (not before it is scoped and reviewed) |

## 3. Frontend

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Vue 3 | UI framework | MIT (checked) | Yes | No | None | None | Mandatory |
| TypeScript | Typed JavaScript | Apache-2.0 (checked) | Yes | No | None | None | Dev |
| Vite | Build tool and dev server | MIT (checked) | Yes | No | None | None; dev server is local only | Dev |
| Vuetify | UI component library | MIT (checked) | Yes | No | None | None; fonts and icons must be bundled locally, not loaded from a CDN, to avoid third-party requests | Mandatory |
| Pinia | State management | MIT (checked) | Yes | No | None | None | Mandatory |
| Vue Router | Routing | MIT (checked) | Yes | No | None | None | Mandatory |
| Leaflet | Map rendering only | BSD-2-Clause (checked) | Yes | No (library) | None for the library | Map **tiles** are a separate dependency; a tile request reveals user IP and viewed area to the tile host | Mandatory (library) |
| @mdi/font (TSS-003) | Icon font, bundled locally (no CDN) | Apache-2.0 for the icons, per the Pictogrammers Free License file (verified, licence file in `Templarian/MaterialDesign-Webfont`; npm metadata agrees) | Yes | No | None | None; served from the app itself | Mandatory |
| vue-router, pinia, vue, vuetify (TSS-003) | Installed at the versions in `apps/web/package-lock.json` | MIT (checked) | Yes | No | None | None | Mandatory |
| @vitejs/plugin-vue, vite-plugin-vuetify (TSS-003) | Vite plugins | MIT (plugin-vue verified, licence file; vite-plugin-vuetify checked, registry metadata) | Yes | No | None | None | Dev |
| vue-tsc (TSS-003) | Type checking for `.vue` files | MIT (verified, licence file in `vuejs/language-tools`) | Yes | No | None | None | Dev |
| @vue/test-utils, jsdom (TSS-003) | Component tests | MIT (verified, licence files in `vuejs/test-utils` and `jsdom/jsdom`) | Yes | No | None | None | Dev. `npm audit` reports moderate dev-only findings in transitive dependencies of `@vue/test-utils`; see Q-035 |
| ESLint, @eslint/js, eslint-plugin-vue, typescript-eslint (TSS-003) | Linting | MIT (ESLint and typescript-eslint verified, licence files; the others checked, registry metadata) | Yes | No | None | None | Dev |
| @types/node (TSS-003) | Node type definitions | MIT (verified, licence file in `DefinitelyTyped/DefinitelyTyped`) | Yes | No | None | None | Dev |
| Map tile provider | Background map imagery | **Undecided** | Possible but resource-heavy | Must **not** need a key tied to a billable account | Must be genuinely free or self-hosted; any metered provider is excluded | Third-party tile hosts see user requests | **Not approved** (Q-026) |

## 3a. Known audit findings (development only)

`npm audit` on `apps/web`, rechecked 2026-12-11: **5 moderate, 0 high, 0 critical**. `npm audit --omit=dev` reports **0**, and `npm ls --omit=dev` shows none of these packages, so nothing here is in the production bundle or any runtime dependency.

| Package (installed) | Advisory | Path |
| --- | --- | --- |
| minimatch 10.2.6 | GHSA-g3hv-75wg-m249 (denial of service via globparts amplification, `>=7.0.0 <11.0.1`); GHSA-c859-jr93-m5j4 (`minimatch.escape()` output, `>=7.4.0 <=11.0.7`) | `@vue/test-utils` 2.6.0 > `js-beautify` 2.0.3 > `editorconfig` 3.0.2 and `glob` 13.0.7 > `minimatch` |
| glob 13.0.7 | GHSA-qxr8-q827-836c (`ignore` patterns lack the brace-expansion limit); GHSA-c6wh-w8c3-cv3g (absolute `ignore` pattern bypassed when the path contains braces); range `<=14.0.5` | `@vue/test-utils` > `js-beautify` > `glob` |
| editorconfig 3.0.2, js-beautify 2.0.3, `@vue/test-utils` 2.6.0 | Reported only because they depend on the packages above | direct dev dependency `@vue/test-utils` |

- **Why accepted for now:** the affected code runs only in a developer's or CI's test run, on file patterns the project controls, never on user input. `@vue/test-utils` uses `js-beautify` only to pretty-print HTML in `wrapper.html()`.
- **Fix offered by npm:** downgrade `@vue/test-utils` to 2.4.11 (a breaking change). **Not applied**; a silent downgrade would trade a theoretical dev-time risk for an older, unreviewed test library.
- **Other options, not applied:** an npm `overrides` entry forcing newer `minimatch`/`glob`, or replacing `@vue/test-utils`. Both are for the architecture lead to choose (Q-035). No paid tooling is involved in any option.
- Re-run `npm audit` when `@vue/test-utils` or `js-beautify` publishes a release.

## 4. Backend

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Python | Language runtime | PSF licence (expected) | Yes | No | None | None | Mandatory |
| FastAPI | Web API framework | MIT (checked) | Yes | No | None | None | Mandatory |
| Pydantic | Validation and schemas | MIT (checked) | Yes | No | None | None | Mandatory |
| SQLAlchemy | ORM and SQL toolkit | MIT (checked) | Yes | No | None | None | Mandatory |
| Alembic | Database migrations | MIT (checked) | Yes | No | None | None; no migrations exist yet | Mandatory |
| pydantic-settings | Environment-based configuration (reads `SS_*` variables) | MIT (verified, licence file `LICENSE` in `pydantic/pydantic-settings`; PyPI metadata agrees) | Yes | No | None | Reads local environment and `.env` files only; `.env` must stay out of Git | Mandatory |
| psycopg 3 (`psycopg`, optionally `psycopg[binary]`) | PostgreSQL driver | **LGPL-3.0-only** (verified, `LICENSE.txt` in `psycopg/psycopg`; PyPI metadata agrees; disclosure and Q-034 kept) | Yes | No | None | Talks only to the local database | Mandatory. The LGPL is a weak copyleft licence; using the unmodified library is the intended case, but redistributing a bundled application would carry LGPL obligations that need review. Do not modify or vendor it without checking |
| uvicorn (TSS-003) | ASGI server (`uvicorn[standard]`) | BSD-3-Clause (verified, `LICENSE.md` in `encode/uvicorn`; PyPI metadata agrees) | Yes | No | None | None | Mandatory |
| httpx2 (TSS-003) | HTTP client used only by Starlette's `TestClient` in tests (replaces `httpx`, whose use by Starlette is deprecated) | BSD-3-Clause (verified, `LICENSE.md` in `pydantic/httpx2`) | Yes | No | None | None | Dev |
| uv | Python environment and dependency manager, lockfile (`uv.lock`) | MIT OR Apache-2.0 (verified, `LICENSE-MIT` and `LICENSE-APACHE` in `astral-sh/uv`; PyPI metadata agrees). The MIT file's copyright lines name Astral Software Inc. and OpenAI; licence terms are unchanged | Yes | No | None | Downloads packages from the Python package index; no account | Dev tooling only; replaceable by `venv` and `pip`. Not a runtime dependency |

## 5. Database

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PostgreSQL 16 (TSS-003, official `postgres:16` Docker image) | Primary database | PostgreSQL Licence (expected) | Yes, same host initially | No | None | Data stays on host | Mandatory |
| PostGIS 3.x (TSS-003, Debian package `postgresql-16-postgis-3` inside the local image) | Spatial extension | GPL-2.0-or-later (expected; check obligations if ever redistributed) | Yes | No | None | None | Mandatory |
| pgvector | Vector similarity (duplicate detection) | PostgreSQL Licence (expected) | Yes | No | None | Embeddings require a **locally run** model; none planned yet | Future, only when required |
| pg_trgm | Fuzzy name search | Ships with PostgreSQL contrib (expected) | Yes | No | None | None | Optional |

Managed cloud databases are **excluded**.

## 6. Document processing

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pypdf | PDF reading | BSD-3-Clause (checked) | Yes | No | None | Documents processed locally | Mandatory |
| pdfplumber | PDF text and table extraction | MIT (checked, classifier) | Yes | No | None | Local | Mandatory |
| Tesseract OCR | Scanned-document OCR | Apache-2.0 (expected) | Yes | No | None | Local; language data (for example Hindi) is a separate download whose licence must be checked (Q-006) | Mandatory |

OCR output is machine-extracted and stays unverified until human review (`EVIDENCE_VERIFICATION_MODEL.md`). Paid OCR services are **excluded**.

## 7. Geospatial

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Shapely | Geometry operations | BSD-3-Clause (checked) | Yes | No | None | None | Mandatory |
| GeoPandas | Geospatial dataframes | BSD-3-Clause (checked) | Yes | No | None | None | Mandatory |

Geocoding services and paid map APIs are **excluded**. No geocoder is planned; locations are chosen on a map or taken from source documents.

## 8. Data acquisition

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Python HTTP clients | Single-document downloads from permitted sources | Varies by library; choose at adoption | Yes | No | None | Requests identify the project; use a generic client name | Mandatory |
| Scrapy | Crawling framework | BSD-3-Clause (checked) | Yes | No | None | Only for sources whose terms permit it | Optional, per-source approval |
| Playwright (Python) | Browser automation when unavoidable | Apache-2.0 (checked) | Yes | No | None | Downloads browser binaries (their licences to be checked) | Optional, per-source approval |

Rules: official downloads, public datasets, official APIs and manual uploads come first. Paid proxy networks, paid CAPTCHA solvers and paid scraping platforms are **excluded**. Protections are never bypassed. Each automated source needs a recorded terms review in `GOVERNMENT_SOURCE_REGISTER.md` before use.

## 9. Testing and quality

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pytest (TSS-003) | Python tests | MIT (checked) | Yes | No | None | None | Dev |
| Vitest (TSS-003) | Frontend unit tests | MIT (checked) | Yes | No | None | None | Dev |
| Playwright Test (TSS-003) | End-to-end tests; `npx playwright install chromium` downloads a browser binary (Chromium, BSD-style, via the Playwright CDN; no account or key) | Apache-2.0 (checked) | Yes | No | None | None | Dev |
| Ruff (TSS-003) | Python lint and format | MIT (checked) | Yes | No | None | None | Dev |
| ESLint | JavaScript/TypeScript lint | MIT (checked) | Yes | No | None | None | Dev |
| markdownlint-cli2 | Markdown lint (already used) | MIT (expected) | Yes | No | None | None | Dev |

## 10. Hosting and operations

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VPS (owner's hosting plan) | Runs everything | n/a | n/a | Account with host | **The only planned production cash cost** | Host provider can access the machine | Mandatory |
| Nginx **or** Caddy | Serve the Vue build, reverse proxy | BSD-2-Clause (Nginx, expected); Apache-2.0 (Caddy, expected) | Yes | No | None | Local logs only | Mandatory (one of the two; choice open, Q-027) |
| Let's Encrypt | Free HTTPS certificates | Free public service, not software | Needs outbound access to the CA | No account key to a paid service | None today; service terms and rate limits can change | Domain names appear in public certificate logs | Mandatory for HTTPS; certificates can also come from the host if it ever changes |
| Local logs | Operational logging | n/a | Yes | No | Disk | May contain personal data; retention to be set (Q-004) | Mandatory |
| Scheduled backups to local disk | Database and document backups | Tools to be chosen (for example `pg_dump`, standard archive tools) | Yes | No | Disk | Backups contain personal data and must be protected | Mandatory |
| Off-host backup location | Protects against losing the VPS | **Undecided**; must be self-hosted or genuinely free | Yes, or free storage with no billing path | No billable account | A paid backup service, including a hosting add-on, is excluded | Personal data would leave the host; must be encrypted | **Not approved** (Q-029) |
| Docker Engine and Compose (TSS-003) | Packaging and local development; base images `postgres:16`, `python:3.12-slim`, `node:26-alpine` (all pulled from Docker Hub without an account) | Apache-2.0 (Engine, expected). Docker Desktop has separate commercial terms for some organisations | Yes | No | None for Engine | None | Optional; prefer Engine |
| GitHub Actions | CI for Markdown and structure checks | Hosted service; free allowances depend on repository visibility and plan and may change | No | Repo permissions only | **Free allowance not guaranteed** | Code and logs processed by GitHub | Dev only, **never a runtime dependency**. All checks are plain scripts that also run locally |
| Managed databases, hosted monitoring, hosted queues, paid object storage, external paid backup services | n/a | n/a | n/a | n/a | n/a | n/a | **Excluded**, even when offered as hosting add-ons |

Background work, if needed, uses PostgreSQL-backed jobs or a local scheduler (Q-028). No hosted queue.

## 11. AI

| Name | Purpose | Licence | Self-host | API key | Cost | Privacy | Role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Provider-independent AI interface | Internal Python interface; no vendor SDK required | Project code | Yes | **No** | None | None | Future (TSS-003 does not implement any LLM integration) |
| Local inference runtime (Ollama or another open-source runtime) | Optional local models | Ollama: MIT (expected) | Yes | No | None, but needs RAM/CPU/GPU | Data stays on host | Future, **only after** measuring the VPS (Q-030) |
| Local model weights | Used by the runtime | **Each model has its own licence**, some restrict use | Yes | No | Disk, compute | Local | Future; licence review per model |
| LangGraph | Possible orchestration library | MIT (checked) | Yes as a library | No | None for the library. Hosted LangGraph/LangSmith products are **excluded** | Telemetry and tracing settings must be off by default | Future, re-evaluate at agent phase (Q-031) |
| Commercial LLM APIs and metered AI services (OpenAI, Anthropic, Google Gemini, others) | n/a | n/a | No | Yes | Usage-based | Data leaves host | **Excluded entirely**, including as an optional adapter. Only the owner explicitly changing D-009 could reopen this |
| Claude Pro (owner's subscription) | Manual development and research assistance | n/a | No | Not an application API | Owner's own subscription | Owner's responsibility | **Not an application dependency** |

AI is optional everywhere: the application must run with no AI service present. AI output remains unverified until human review.

## 12. Other services

| Service | Decision |
| --- | --- |
| Paid email or SMS APIs | Excluded, including as optional adapters. No notifications beyond in-app are planned. Any future email path may use only a self-hosted mail server, or a host-provided SMTP server that is included in the hosting plan with no per-message or overage charge, as an off-by-default adapter |
| Paid geocoding and map APIs | Excluded |
| Paid OCR | Excluded |
| Paid scraping, proxy or CAPTCHA services | Excluded |
| Authentication providers | Must be self-hostable or first-party; no mandatory hosted identity service (Q-002) |
| Analytics, monitoring and error-tracking SaaS | Excluded, including free tiers of metered services |
| Third-party CDNs for fonts, scripts, icons | Avoided; bundle assets locally |

## 13. Review checklist for any new dependency

1. Is it free and open source with a licence compatible with the project? (Read the licence file.)
2. Does it run on the single VPS without a vendor account or key?
3. Does it send data or telemetry off the host? Is that disabled by default?
4. Does it have an optional paid tier, and could the code path silently use it?
5. Is it mandatory at runtime? If so, what happens if it disappears?
6. Entry added here in the same PR. If any answer implies a paid or metered service or a billable key, the dependency is rejected. There is no engineering or reviewer exception; only the owner explicitly changing D-009 could change that.

The repository check `.github/scripts/check-dependencies.sh` is a **partial denylist** of known paid-service packages (package manifests and lockfiles, including `package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `poetry.lock`, `pyproject.toml` and requirements files). It does not detect unknown or renamed packages, direct HTTP calls to paid services, or services reached without a package, and it gives no guarantee that no paid service is used. It is tested by `tests/dependency-check/run-tests.sh`. It is not a substitute for this review.
