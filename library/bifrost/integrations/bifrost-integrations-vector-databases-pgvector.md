---
title: "pgvector"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use pgvector."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector-2.md
---

# pgvector

> Source: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use pgvector.

> PostgreSQL pgvector integration for vector storage in Bifrost.

## pgvector

[pgvector](https://github.com/pgvector/pgvector) adds vector similarity search to PostgreSQL. With it, Bifrost keeps its vectors in a PostgreSQL database, so a deployment that already runs PostgreSQL needs no separate vector database.

## Key Features

* Runs on PostgreSQL: the same database as the config or logs store, or a separate one
* HNSW indexes: approximate nearest-neighbour search, with filters on stored properties
* Shared across replicas: every Bifrost replica reads and writes the same tables
* Own connection pool: pgvector connects with its own settings and pool, like the other vector stores

## Requirements

* PostgreSQL with the pgvector extension, version 0.8.0 or later. 0.8.0 is the first release with iterative index scans, which a filtered search needs to return a full set of results.
* At startup Bifrost runs CREATE EXTENSION IF NOT EXISTS vector when its database user is allowed to. If it is not, Bifrost refuses to start and prints the command a database administrator has to run.
* Bifrost does not upgrade an installed extension. An older version makes it refuse to start with the ALTER EXTENSION vector UPDATE; command to run.
* The extension's schema must be on the database user's search_path. If it is not, the startup error names the schema and gives an ALTER ROLE ... SET search_path command that keeps the current entries.

## Setup & Installation

Local PostgreSQL:

```bash theme={null}
# PostgreSQL 16 with the pgvector extension available
docker run -d \
  --name pgvector \
  -p 5432:5432 \
  -e POSTGRES_USER=bifrost \
  -e POSTGRES_PASSWORD=bifrost_password \
  -e POSTGRES_DB=bifrost \
  pgvector/pgvector:0.8.0-pg16
```

Managed PostgreSQL (Amazon RDS, Cloud SQL, Azure Database for PostgreSQL, Supabase, and others): the extension is available but has to be created in the database, and older engine versions offer a pgvector older than 0.8.0. Check what the database offers before enabling it:

```sql theme={null}
SELECT default_version, installed_version FROM pg_available_extensions WHERE name = 'vector';
```

default_version must be 0.8.0 or later; if it is not, upgrade the engine's minor version. If Bifrost's user may not create extensions, have an administrator run CREATE EXTENSION vector; in the database first.

## Configuration Options

> [tab] Go SDK
>
> ```go theme={null}
> import (
>     "github.com/maximhq/bifrost/core/schemas"
>     "github.com/maximhq/bifrost/framework/postgresconn"
>     "github.com/maximhq/bifrost/framework/vectorstore"
> )
>
> vectorConfig := &vectorstore.Config{
>     Enabled: true,
>     Type:    vectorstore.VectorStoreTypePgVector,
>     Config: vectorstore.PgVectorConfig{
>         Config: postgresconn.Config{
>             Host:     schemas.NewSecretVar("localhost"),
>             Port:     schemas.NewSecretVar("5432"),
>             User:     schemas.NewSecretVar("bifrost"),
>             Password: schemas.NewSecretVar("env.PGVECTOR_PASSWORD"),
>             DBName:   schemas.NewSecretVar("bifrost"),
>             SSLMode:  schemas.NewSecretVar("disable"),
>         },
>     },
> }
>
> store, err := vectorstore.NewVectorStore(context.Background(), vectorConfig, logger)
> ```
>
> The store owns its connection pool; store.Close(ctx, "") closes it.
