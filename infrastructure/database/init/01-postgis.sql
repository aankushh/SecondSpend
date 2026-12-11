-- Runs once, when the database volume is first created.
-- Enables PostGIS only. No application tables are created here (TSS-003 defines none).
CREATE EXTENSION IF NOT EXISTS postgis;
