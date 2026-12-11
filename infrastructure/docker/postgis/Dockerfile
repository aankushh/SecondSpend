# PostgreSQL 16 with PostGIS from the Debian/PGDG packages.
# Built locally because the community postgis/postgis image has no arm64 build.
# Local development only (TSS-003). Not a production image.
FROM postgres:16
RUN apt-get update \
 && apt-get install -y --no-install-recommends postgresql-16-postgis-3 \
 && rm -rf /var/lib/apt/lists/*
