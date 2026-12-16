---
title: "Bifrost Deployment Requirements: PostgreSQL (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Deployment Requirements: PostgreSQL (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract-3.md
---

# Bifrost Deployment Requirements

> Source: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Deployment Requirements: PostgreSQL (cont. 1).

## PostgreSQL (cont. 1)

The config store and log store use separate connection pools. Each pool defaults to 50 maximum open connections and 5 idle connections per Bifrost process, and both defaults are configurable. Include both pools when setting the database connection limit.

With Helm, override either pool independently in the same values file used for the deployment:

```yaml theme={null}
storage:
  configStore:
    maxOpenConns: 50
    maxIdleConns: 5
  logsStore:
    maxOpenConns: 50
    maxIdleConns: 5
```

Adjust these values to the database connection limit and replica count. The maximum Bifrost connection allocation is replica count × (config-store maxOpenConns + log-store maxOpenConns). In config.json, use max_open_conns and max_idle_conns inside each PostgreSQL store's config object. See [Storage configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) for the complete fields.

Verify the connection from the same network used by Bifrost:

```bash theme={null}
PGPASSWORD='<POSTGRES_PASSWORD>' psql \
  "host=<POSTGRES_HOST> port=5432 dbname=bifrost user=bifrost sslmode=require" \
  -c "SHOW server_version;" \
  -c "SHOW server_encoding;" \
  -c "SELECT current_user, current_database();"
```

The connection should succeed, server_version should report PostgreSQL 16 or later, and server_encoding should return UTF8.

## Configuration and secrets

The container has defaults for its basic runtime settings:

| Setting | Default | How Bifrost uses it |
| - | - | - |
| APP_HOST | 0.0.0.0 | Address used by the HTTP listener |
| APP_PORT | 8080 | HTTP port used by the API, dashboard, health check, and metrics |
| APP_DIR | /app/data | Location of config.json and local runtime files; persistence is used when an OSS store uses SQLite |
| LOG_LEVEL | info | Process log level: debug, info, warn, or error |
| LOG_STYLE | json | Process log format: json or pretty |
| GOMEMLIMIT | Unset | Go runtime memory target; a common starting point is about 90% of the container memory limit |
| BIFROST_ENCRYPTION_KEY | No generated value | Stable secret used to protect persisted sensitive configuration |
| BIFROST_SETUP_TOKEN | Unset | Bootstrap secret used only to create the first admin account; setup_token in config.json can reference this variable |

The official container entrypoint uses APP_HOST, APP_PORT, and APP_DIR. Use those names when configuring a container platform.

Provider keys and integration credentials can be referenced from config.json with env.VARIABLE_NAME. For example:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "setup_token": "env.BIFROST_SETUP_TOKEN",
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "primary",
          "value": "env.OPENAI_API_KEY",
          "models": ["*"]
        }
      ]
    }
  }
}
```

Keep the encryption key stable across restarts, replicas, upgrades, backups, and restores. Losing or changing it can make persisted encrypted values unreadable.

## Configuration and secrets (cont. 1)

Configure setup_token before starting a deployment that does not have an admin account. It accepts a literal value, an env.VARIABLE_NAME reference, or a vault.path reference; BIFROST_SETUP_TOKEN is also used when setup_token is absent. The token is never persisted or logged, must be identical across replicas, and is required only when [creating the first admin account](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md).

Use [config.json](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json.md) for application configuration and [Helm Values](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md) for Kubernetes configuration.
