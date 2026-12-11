# infrastructure/database

Database tooling for local development.

- `init/01-postgis.sql` enables the PostGIS extension when the Compose database volume is first created. It creates **no application tables**.
- Alembic lives in [`services/api/migrations`](../../services/api/migrations). It is configured but has **no revisions**: the civic schema in [DATABASE_SCHEMA](../../docs/DATABASE_SCHEMA.md) is conceptual, not approved, and nothing creates it.

Credentials come from environment variables (`SS_DB_*`); none are stored in this repository. The API never creates tables on startup.

> **Status:** PostGIS enabled; no domain schema or migrations (see [IMPLEMENTATION_STATUS](../../docs/IMPLEMENTATION_STATUS.md)).
