---
title: "Setting Up: Optional: DB-backed config.json"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting Up: Optional: DB-backed config.json."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-4.md
---

# Setting Up

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting Up: Optional: DB-backed config.json.

## Optional: DB-backed config.json

> [!NOTE]
>
> You can view entire config schema [here](https://www.getbifrost.ai/schema)

When to use: Bootstrap from file, then keep runtime UI/API configuration available.

Create config.json in your app directory:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "client": {
    "drop_excess_requests": false
  },
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "openai-key-1",
          "value": "env.OPENAI_API_KEY",
          "models": ["gpt-4o-mini", "gpt-4o"],
          "weight": 1.0
        }
      ]
    }
  },
  "config_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "./config.db"
    }
  }
}
```

With config_store omitted or enabled:

* UI is enabled - full real-time configuration via web interface
* Database check - Bifrost reconciles config.json against the config store using a content-based hash per entity
  * Empty DB: Bootstraps database with config.json settings, then uses DB for runtime reads
  * Existing DB: Compares each entity's file hash to the stored ConfigHash. In default split mode, unchanged file-backed entities keep the DB copy so UI/API edits are preserved. If you edit that entity in config.json, the file definition overwrites the DB copy for that entity.
* Persistent storage - all changes saved to database immediately

## Mode 2: File-only config.json

When to use: Advanced setups, GitOps workflows, or when UI is not needed.

Set config_store.enabled to false when config.json should be the only configuration source:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "openai-key-1",
          "value": "env.OPENAI_API_KEY",
          "models": ["gpt-4o-mini", "gpt-4o"],
          "weight": 1.0
        }
      ]
    }
  },
  "config_store": {
    "enabled": false
  }
}
```

* Config UI/API edits are unavailable - no config store is initialized
* Read-only file - Bifrost never modifies config.json
* Memory-only config - settings are loaded into memory at startup
* Restart required - changes to config.json apply after restart

The Three Stores Explained:

* Config Store: Stores provider configs, API keys, MCP settings - Required for UI functionality
* Logs Store: Stores request logs shown in UI - Optional, can be disabled
* Vector Store: Used for semantic caching - Optional, can be disabled

## PostgreSQL UTF8 Requirement

> [!NOTE]
>
> The minimum PostgreSQL version required is 16 or above.

> [!NOTE]
>
> For the log store, Bifrost creates materialized views to improve analytics performance. Ensure
> that the PostgreSQL user has the necessary permissions to perform these operations on the target
> schema.

> [!NOTE]
>
> If you are behind PgBouncer in transaction pooling mode, RDS Proxy or any proxy that does not guarantee session affinity, Bifrost migrations may fail due to concurrent session locking issues.

If you use PostgreSQL for config_store or logs_store, the target database must use UTF8 encoding.

Use template0 when creating the database so PostgreSQL applies UTF8 and locale settings explicitly:

```sql theme={null}
CREATE DATABASE bifrost
  WITH TEMPLATE template0
       ENCODING 'UTF8'
       LC_COLLATE '<your-locale>'
       LC_CTYPE '<your-locale>';
```

Use locale names that exist in your Postgres image/host (for example, en_US.UTF-8, C.UTF-8, or another installed UTF-8 locale).

Verify the database encoding:

```sql theme={null}
SELECT datname, pg_encoding_to_char(encoding) AS encoding
FROM pg_database
WHERE datname = 'bifrost';
```

If the database is not UTF8, Bifrost startup/migrations can fail with:

```text theme={null}
simple protocol queries must be run with client_encoding=UTF8
```

If you already created a SQL\_ASCII database, create a new UTF8 database and update your Bifrost DB config to point to it.
