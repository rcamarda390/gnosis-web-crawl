---
title: "pgvector: Configuration Options (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use pgvector: Configuration Options (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector.md
  - by-subject/bifrost/integrations/bifrost-integrations-vector-databases-pgvector-3.md
---

# pgvector

> Source: https://docs.getbifrost.ai/integrations/vector-databases/pgvector.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use pgvector: Configuration Options (cont. 1).

## Configuration Options (cont. 1)

> [tab] config.json
>
> Same database as the logs store:
>
> ```json theme={null}
> {
>   "logs_store": {
>     "enabled": true,
>     "type": "postgres",
>     "config": {
>       "host": "env.PG_HOST",
>       "port": "5432",
>       "user": "bifrost",
>       "password": "env.PG_PASSWORD",
>       "db_name": "bifrost",
>       "ssl_mode": "require"
>     }
>   },
>   "vector_store": {
>     "enabled": true,
>     "type": "pgvector",
>     "config": {
>       "host": "env.PG_HOST",
>       "port": "5432",
>       "user": "bifrost",
>       "password": "env.PG_PASSWORD",
>       "db_name": "bifrost",
>       "ssl_mode": "require"
>     }
>   }
> }
> ```
>
> Separate database, with a smaller pool:
>
> ```json theme={null}
> {
>   "vector_store": {
>     "enabled": true,
>     "type": "pgvector",
>     "config": {
>       "host": "vectors.example.com",
>       "port": "5432",
>       "user": "bifrost_vectors",
>       "password": "env.PGVECTOR_PASSWORD",
>       "db_name": "vectors",
>       "ssl_mode": "verify-full",
>       "max_open_conns": 20
>     }
>   }
> }
> ```
>
> Dynamic credentials (for example Amazon RDS IAM authentication):
>
> ```json theme={null}
> {
>   "vector_store": {
>     "enabled": true,
>     "type": "pgvector",
>     "config": {
>       "host": "mydb.abc123.us-east-1.rds.amazonaws.com",
>       "port": "5432",
>       "user": "bifrost",
>       "password_command": {
>         "command": "aws",
>         "args": ["rds", "generate-db-auth-token", "--hostname", "mydb.abc123.us-east-1.rds.amazonaws.com", "--port", "5432", "--username", "bifrost"],
>         "cache_ttl": "10m"
>       },
>       "db_name": "bifrost",
>       "ssl_mode": "require"
>     }
>   }
> }
> ```

## Configuration Reference

The config block takes the same connection settings as a PostgreSQL config or logs store, without the logs store's materialized-view and migration settings.

| Field | Type | Default | Description |
| - | - | - | - |
| host | string | — | Database host. Supports env.VAR_NAME syntax. Required. |
| port | string | — | Database port. Required. |
| user | string | — | Database user. Required. |
| password | string | — | Database password. Supports env.VAR_NAME syntax. Set this or password_command. |
| password_command | object | — | Command run without a shell whose stdout is the password: command (required), args, timeout (default 10s), and cache_ttl (default 60s). Set this or password. |
| db_name | string | — | Database name. Required. |
| ssl_mode | string | — | disable, allow, prefer, require, verify-ca, or verify-full. Required. |
| max_idle_conns | integer | 5 | Idle connections kept in pgvector's pool. 0 also means the default. |
| max_open_conns | integer | 50 | Open connections in pgvector's pool. |
| conn_max_lifetime | string | — | Maximum lifetime of a connection (Go duration, e.g. 1h). |
| conn_max_idle_time | string | 5m | How long an idle connection is kept. |
| statement_timeout | string | 120s | statement_timeout set on every connection. "0" leaves the server default. |
| idle_in_transaction_session_timeout | string | 120s | idle_in_transaction_session_timeout set on every connection. "0" leaves the server default. |

## How Vectors Are Stored

* One table per namespace. pgvector indexes only fixed-dimension columns, so each namespace gets its own table, named from a hash of the namespace and its dimension. The vector_store_namespaces table maps namespaces to their tables.
* Indexing by dimension. Up to 2,000 dimensions a namespace gets an HNSW index on the vector column. From 2,001 to 4,000 it gets an HNSW index over a halfvec expression, and results are re-ranked at full precision. Above 4,000, up to the 16,000 maximum, searches are exact.
* Properties are one jsonb column with a GIN index, which serves equality and contains filters. Integer properties declared when the namespace is created also get a btree index, which serves range filters.
* Entries without a vector are allowed, so caches that store metadata-only entries work as they do on Redis.
