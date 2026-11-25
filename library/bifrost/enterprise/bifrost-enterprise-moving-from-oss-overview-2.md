---
title: "Overview: Migrating SQLite to PostgreSQL with pgloader"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Migrating SQLite to PostgreSQL with pgloader."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-overview.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Migrating SQLite to PostgreSQL with pgloader.

## Migrating SQLite to PostgreSQL with pgloader

[pgloader](https://github.com/dimitri/pgloader) is the recommended one-shot migration tool. It reads the SQLite file directly, translates the schema, and streams data into PostgreSQL using the native COPY protocol in a single command. It also handles type mapping and skips bad rows instead of aborting the whole load.

Install pgloader:

```bash theme={null}
# Debian / Ubuntu
sudo apt-get install pgloader

# macOS
brew install pgloader

# Or run via Docker
docker run --rm -v "$PWD":/data dimitri/pgloader \
  pgloader /data/migrate.load
```

One-shot migration (CLI form):

```bash theme={null}
pgloader \
  ./bifrost.db \
  postgresql://bifrost:PASSWORD@postgres-host:5432/bifrost
```

Reusable migration script (migrate.load):

```text theme={null}
LOAD DATABASE
  FROM   sqlite:///var/bifrost/data/bifrost.db
  INTO   postgresql://bifrost:PASSWORD@postgres-host:5432/bifrost

WITH    include drop, create tables, create indexes, reset sequences
SET     work_mem to '256MB', maintenance_work_mem to '512MB';
```

```bash theme={null}
pgloader migrate.load
```

> [!NOTE]
>
> pgloader is a one-shot loader, not a continuous replicator. Stop the OSS Bifrost gateway before running the migration so no writes land in SQLite after the snapshot is taken. For databases under 10 GB this typically completes in well under an hour.

Reference: [pgloader SQLite documentation](https://pgloader.readthedocs.io/en/latest/ref/sqlite.html), [Render's SQLite-to-Postgres guide](https://render.com/articles/how-to-migrate-from-sqlite-to-postgresql).

## After the migration

Point Bifrost Enterprise at the new PostgreSQL DSN in your config.json (or the equivalent Helm value). Boot a single Enterprise pod first and confirm it migrates the schema cleanly before scaling out - see [Sizing & redundancy](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-sizing.md) for the recommended pod and DB shapes.

## Pre-flight checklist

1. Snapshot your SQLite file

Stop the OSS gateway and copy bifrost.db to a safe location. This is your rollback point.

2. Provision PostgreSQL

Pick a production-grade PostgreSQL service. See [Sizing](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-sizing.md) for hardware recommendations.

3. Run pgloader

Migrate the SQLite snapshot into PostgreSQL with the command above. Verify row counts on a couple of representative tables.

4. Point Enterprise at the new DSN

Update the database URL in config.json (or your Helm values) to the PostgreSQL DSN.

5. Apply hardening before exposing the gateway

Work through [Security hardening](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md) before allowing inference traffic.
