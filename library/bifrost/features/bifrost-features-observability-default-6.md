---
title: "Built-in Observability: WebSocket"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: WebSocket."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-5.md
  - by-subject/bifrost/features/bifrost-features-observability-default-7.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: WebSocket.

## WebSocket

Subscribe to real-time log updates for live monitoring:

```javascript theme={null}
const ws = new WebSocket('ws://localhost:8080/ws') // ws://localhost:8080/<prefix>/ws under server.base_path

ws.onmessage = (event) => {
  const logUpdate = JSON.parse(event.data)
  console.log('New log entry:', logUpdate)
}
```

## Background jobs

Long operations run in the background so you can keep using the page. Find them in the bell icon in the top bar, on the Background jobs tab. The bell always opens on Notifications. Each tab has a badge, showing unread notifications on one and running jobs on the other.

| Job | Started by |
| - | - |
| Recalculating log costs | Recalculate cost on the logs page |
| Indexing logs for Warp | A Warp log index backfill |
| Computing Warp topics | Seed topics in Warp settings, once per embedding model |
| Discovering new Warp topics | Warp itself, hourly, once the new topic threshold of indexed requests match no existing topic (100 by default) |
| Virtual key expiry cleanup | The daily cleanup of [expired virtual keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md#key-expiry) |

Each job shows its status and, if it reports progress, a progress bar. Totals are approximate, so a finished job's count can be slightly off. To stop a running job, click Cancel on its row, then Stop job. A cancelled job does not resume. Dismiss a finished job from its row, or click Clear finished in the panel header to remove them all. On the Notifications tab, that spot holds Mark all read.

Only administrators see jobs. Without View on the BackgroundJobs [RBAC resource](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md), the tab is hidden. Cancelling needs Update on the same resource.

GET /api/sidekiq/jobs returns all pending and running jobs, plus jobs finished in the last 24 hours. Results are newest first, up to 50.

## Log Store Options

Choose the right storage backend for your scale and requirements.

The logging plugin is automatically enabled in Gateway mode with SQLite storage by default. You can configure it to use PostgreSQL by setting the logs_store configuration in your config.json file.

### Current Support

> [tab] SQLite (Default)
>
> * Best for: Development, small-medium deployments
> * Performance: Excellent for read-heavy workloads
> * Setup: Zero configuration, single file storage
> * Limits: Single-writer, local filesystem only
>
> ```json theme={null}
> {
>     "logs_store": {
>         "enabled": true,
>         "type": "sqlite",
>         "config": {
>             "path": "./logs.db"
>         }
>     }
> }
> ```

> [tab] PostgreSQL
>
> * Best for: High-volume production deployments
> * Performance: Excellent concurrent writes and complex queries
> * Features: Advanced indexing, partitioning, replication
> * Requirement: PostgreSQL database must be UTF8 encoded (see [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement))
>
> ```json theme={null}
> {
>     "logs_store": {
>         "enabled": true,
>         "type": "postgres",
>         "config": {
>             "host": "localhost",
>             "port": "5432",
>             "user": "bifrost",
>             "password": "postgres",
>             "db_name": "bifrost",
>             "ssl_mode": "disable"
>         }
>     }
> }
> ```

### Planned Support

* MySQL: For traditional MySQL environments.
* ClickHouse: For large-scale analytics and time-series workloads.

## Supported Request Types

The logging plugin captures all Bifrost request types:

* Text Completion (streaming and non-streaming)
* Chat Completion (streaming and non-streaming)
* Responses (streaming and non-streaming)
* Embeddings
* Speech Generation (streaming and non-streaming)
* Transcription (streaming and non-streaming)
* Video Generation

## Logging Headers

Capture specific HTTP request headers into the metadata field of every LLM and MCP log entry. This enables request tracing, tenant identification, and custom debugging without modifying your application code.
