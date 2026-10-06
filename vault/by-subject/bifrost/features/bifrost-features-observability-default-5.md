---
title: "Built-in Observability: API Endpoints (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability: API Endpoints (cont. 1)."
relates_to: ["bifrost-features-observability-default", "bifrost-features-observability-default-4", "bifrost-features-observability-default-6"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability: API Endpoints (cont. 1).

## API Endpoints (cont. 1)

**Response Format**

```json theme={null}
{
    "logs": [...],
    "pagination": {
        "limit": 100,
        "offset": 0,
        "sort_by": "timestamp",
        "order": "desc"
    },
    "stats": {
        "total_requests": 1234,
        "success_rate": 0.85,
        "average_latency": 100,
        "total_tokens": 10000,
        "total_cost": 100
    }
}
```

Perfect for analytics, debugging specific issues, or building custom monitoring dashboards.

## WebSocket

Subscribe to real-time log updates for live monitoring:

```javascript theme={null}
const ws = new WebSocket('ws://localhost:8080/ws')

ws.onmessage = (event) => {
  const logUpdate = JSON.parse(event.data)
  console.log('New log entry:', logUpdate)
}
```

***

## Log Store Options

Choose the right storage backend for your scale and requirements.

The logging plugin is **automatically enabled** in Gateway mode with SQLite storage by default. You can configure it to use PostgreSQL by setting the `logs_store` configuration in your `config.json` file.

### **Current Support**

<Tabs group="log-store-types">
  <Tab title="SQLite (Default)">
    * **Best for**: Development, small-medium deployments
    * **Performance**: Excellent for read-heavy workloads
    * **Setup**: Zero configuration, single file storage
    * **Limits**: Single-writer, local filesystem only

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
  </Tab>

  <Tab title="PostgreSQL">
    * **Best for**: High-volume production deployments
    * **Performance**: Excellent concurrent writes and complex queries
    * **Features**: Advanced indexing, partitioning, replication
    * **Requirement**: PostgreSQL database must be UTF8 encoded (see [PostgreSQL UTF8 Requirement](../../quickstart/gateway/setting-up#postgresql-utf8-requirement))

    ```json theme={null}
    {
        "logs_store": {
            "enabled": true,
            "type": "postgres",
            "config": {
                "host": "localhost",
                "port": "5432",
                "user": "bifrost",
                "password": "postgres",
                "db_name": "bifrost",
                "ssl_mode": "disable"
            }
        }
    }
    ```
  </Tab>
</Tabs>

### **Planned Support**

* **MySQL**: For traditional MySQL environments.
* **ClickHouse**: For large-scale analytics and time-series workloads.

***

## Supported Request Types

The logging plugin captures all Bifrost request types:

* Text Completion (streaming and non-streaming)
* Chat Completion (streaming and non-streaming)
* Responses (streaming and non-streaming)
* Embeddings
* Speech Generation (streaming and non-streaming)
* Transcription (streaming and non-streaming)
* Video Generation

***

## Logging Headers

Capture specific HTTP request headers into the **metadata** field of every LLM and MCP log entry. This enables request tracing, tenant identification, and custom debugging without modifying your application code.

## How It Works

There are two ways headers get captured into log metadata:

**1. Configured Logging Headers** - Define a list of header names in the configuration. The logging plugin looks up each configured header (case-insensitive) and stores its value in the metadata.

**2. `x-bf-lh-*` Prefix (Automatic)** - Any request header with the `x-bf-lh-` prefix is automatically captured into metadata with no configuration needed. The prefix is stripped and the remainder becomes the metadata key.

| Request Header | Metadata Key | Metadata Value |
| - | - | - |
| `x-bf-lh-tenant-id: acme` | `tenant-id` | `acme` |
| `x-bf-lh-env: production` | `env` | `production` |
| `x-bf-lh-region: us-east-1` | `region` | `us-east-1` |

Both methods can be used together - configured headers and `x-bf-lh-*` headers are merged into the same metadata map.
