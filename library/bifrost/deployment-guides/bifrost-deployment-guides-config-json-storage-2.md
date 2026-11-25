---
title: "Storage: Disabled (file-only mode)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Disabled (file-only mode)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-3.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Disabled (file-only mode).

## Disabled (file-only mode)

Use this when you want Bifrost to read all configuration from config.json only - no configuration database and no config-backed Web UI/API edits.

```json theme={null}
{
  "config_store": {
    "enabled": false
  }
}
```

This is the recommended setup for [multinode OSS deployments](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md) where a shared config.json is the single source of truth.

## logs\_store

Use client.hidden_request_types to hide selected request types from dashboard and log API reads while continuing to store their logs. The same setting is editable in the UI under Logs Settings. See [Hiding request types from the dashboard](by-subject/bifrost/architecture/bifrost-architecture-framework-log-store.md) for configuration examples and behavior.

## SQLite

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "./logs.db"
    }
  }
}
```

## PostgreSQL

```json theme={null}
{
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
    }
  }
}
```

logs_store supports the same dynamic PostgreSQL credential fields as config_store:

| Field | Default | Description |
| - | - | - |
| password | - | Database password (supports env. prefix). Mutually exclusive with password_command; configure exactly one password source. |
| password_command | - | Command executed without a shell to produce the database password on stdout for each new physical connection. Mutually exclusive with password; runtime validation rejects configs that set both fields. Put only the executable path or name in command; pass arguments through args. |
| conn_max_lifetime | - | Maximum lifetime for physical database connections, as a Go duration string such as "10m". |

For high log volumes, increase max_open_conns:

```json theme={null}
{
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
      "max_open_conns": 200
    },
    "retention_days": 90
  }
}
```
