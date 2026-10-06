---
title: "Storage: Mixed Backend Examples"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Storage: Mixed Backend Examples."
relates_to: ["bifrost-deployment-guides-config-json-storage", "bifrost-deployment-guides-config-json-storage-6"]
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage: Mixed Backend Examples.

## Mixed Backend Examples

Each store is configured independently, so you can run the config store and logs store on **different backends — or even different database instances**. This is useful when config and logs have different scaling, cost, or retention profiles.

<Note>
  In `config.json` each store carries its own `config` block, so the two stores can point at entirely separate hosts. The Helm chart shares one PostgreSQL connection across both stores by default; set `storage.logsStore.postgres.enabled: true` to point the logs store at a separate PostgreSQL instance. See [Separate PostgreSQL for Logs](/deployment-guides/helm/storage#separate-postgresql-for-logs).
</Note>

## Config on PostgreSQL #1, Logs on PostgreSQL #2

Keep configuration on a small, highly-available Postgres while sending high-volume logs to a separate Postgres instance sized for write throughput — so log traffic never competes with config reads:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",

  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_CONFIG_HOST",
      "port": "5432",
      "user": "env.PG_CONFIG_USER",
      "password": "env.PG_CONFIG_PASSWORD",
      "db_name": "bifrost_config",
      "ssl_mode": "require",
      "max_idle_conns": 5,
      "max_open_conns": 50
    }
  },

  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_LOGS_HOST",
      "port": "5432",
      "user": "env.PG_LOGS_USER",
      "password": "env.PG_LOGS_PASSWORD",
      "db_name": "bifrost_logs",
      "ssl_mode": "require",
      "max_idle_conns": 10,
      "max_open_conns": 200
    },
    "retention_days": 90
  }
}
```

## Config on PostgreSQL, Logs on ClickHouse

Run configuration on PostgreSQL (transactional, backs the Web UI) while sending logs to ClickHouse for high-volume ingestion and fast analytics. ClickHouse is a logs-store-only backend, so this pairing is the recommended shape for analytics-heavy deployments:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",

  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "env.PG_USER",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require"
    }
  },

  "logs_store": {
    "enabled": true,
    "type": "clickhouse",
    "config": {
      "host": "env.CLICKHOUSE_HOST",
      "port": "9000",
      "database": "bifrost",
      "username": "env.CLICKHOUSE_USER",
      "password": "env.CLICKHOUSE_PASSWORD"
    },
    "retention_days": 30
  }
}
```

***

## Full Storage Example

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",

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
  },

  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "env.PG_USER",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require",
      "max_idle_conns": 10,
      "max_open_conns": 100
    },
    "retention_days": 90,
    "object_storage": {
      "type": "s3",
      "bucket": "env.S3_BUCKET",
      "region": "us-east-1",
      "compress": true,
      "access_key_id": "env.S3_ACCESS_KEY_ID",
      "secret_access_key": "env.S3_SECRET_ACCESS_KEY"
    }
  },

  "vector_store": {
    "enabled": true,
    "type": "weaviate",
    "config": {
      "scheme": "http",
      "host": "weaviate:8080"
    }
  }
}
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
