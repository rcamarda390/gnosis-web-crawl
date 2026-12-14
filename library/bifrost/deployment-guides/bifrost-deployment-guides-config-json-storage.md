---
title: "Storage"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-2.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage.

> Configure Bifrost storage backends in config.json - config_store, logs_store, vector_store, and object storage for logs

Bifrost persists two types of data - config (providers, virtual keys, governance rules) and logs (request/response records). Each has its own store. A vector store is required for semantic caching.

| Store | Purpose | Backends |
| - | - | - |
| config_store | Provider configs, virtual keys, governance rules | SQLite, PostgreSQL |
| logs_store | Request/response logs shown in UI | SQLite, PostgreSQL, ClickHouse + optional S3/GCS/Azure Blob offload |
| vector_store | Semantic response caching | Weaviate, Redis, Valkey, Qdrant, Pinecone, pgvector, Chromem |

> [!NOTE]
>
> If you use PostgreSQL for any store, the target database must be UTF8 encoded. See [PostgreSQL UTF8 Requirement](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md).

## config\_store

> [!NOTE]
>
> When config_store is omitted, Bifrost creates a default SQLite config store in the app directory. Set config_store.enabled to false only when you want file-only configuration with no config-backed Web UI/API edits. See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md).

## SQLite (Default)

Simplest setup - no external database required. Bifrost stores configuration in a local SQLite file.

```json theme={null}
{
  "config_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "./config.db"
    }
  }
}
```

| Field | Description |
| - | - |
| config.path | Path to the SQLite file (relative to app-dir, or absolute) |

## PostgreSQL

Production-grade storage suitable for high-availability and high-throughput deployments.

```json theme={null}
{
  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "env.PG_USER",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require",
      "max_idle_conns": 5,
      "max_open_conns": 50
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| host | - | PostgreSQL host (supports env. prefix) |
| port | - | PostgreSQL port (as string) |
| user | - | Database user (supports env. prefix) |
| password | - | Database password (supports env. prefix). Mutually exclusive with password_command; configure exactly one password source. |
| password_command | - | Command executed without a shell to produce the database password on stdout for each new physical connection. Mutually exclusive with password; runtime validation rejects configs that set both fields. Put only the executable path or name in command; pass arguments through args. |
| db_name | - | Database name |
| ssl_mode | - | "disable", "require", "verify-ca", "verify-full" |
| max_idle_conns | 5 | Maximum idle connections in the pool |
| max_open_conns | 50 | Maximum open connections to the database |
| conn_max_lifetime | - | Maximum lifetime for physical database connections, as a Go duration string such as "10m". |

Use password_command for short-lived database credentials such as AWS RDS IAM auth tokens:

## PostgreSQL (cont. 1)

```json theme={null}
{
  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "your-rds-endpoint.us-east-1.rds.amazonaws.com",
      "port": "5432",
      "user": "bifrost",
      "password_command": {
        "command": "aws",
        "args": [
          "rds",
          "generate-db-auth-token",
          "--hostname",
          "your-rds-endpoint.us-east-1.rds.amazonaws.com",
          "--port",
          "5432",
          "--region",
          "us-east-1",
          "--username",
          "bifrost"
        ],
        "timeout": "10s"
      },
      "db_name": "bifrost",
      "ssl_mode": "require",
      "conn_max_lifetime": "10m"
    }
  }
}
```
