---
title: "Log Exports"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Log Exports."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-2.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Log Exports.

> Offload Bifrost request and response payloads to S3, GCS, or Azure Blob Storage while keeping searchable metadata in the logs database.

Bifrost's log store can be paired with an object storage backend (S3, GCS, or Azure Blob Storage) so that large request/response payloads are streamed to durable object storage while the logs database (SQLite, Postgres, or ClickHouse) keeps only searchable metadata, indexes, and pointers. This keeps the database small and fast, makes payloads cheap to retain for long periods, and lets you query archived traffic from your own data lake.

## How it works

object_storage is not a standalone feature. It is a sub-config of logs_store:

```
logs_store
├── enabled
├── type            (sqlite | postgres | clickhouse)
├── config          (SQLite path, or Postgres / ClickHouse connection)
├── object_storage              ← S3, GCS, or Azure payload offload (optional)
├── object_storage_peers        ← other regions' buckets this node reads from (optional)
├── object_storage_exclude_fields
└── object_storage_exclude_request_types
```

Retention is configured separately, at client_config.log_retention_days - see Retention policy below.

When logs_store.object_storage is set:

1. Bifrost writes per-request metadata (timestamps, provider, model, latency, token counts, cost, status, IDs) to the logs database, along with each failed request's error details (except on content-hidden logs, see below), so error type, error code and status code breakdowns keep working.
2. Large payload fields (request body, response body, streamed chunks, tool call arguments, etc.) are uploaded to the configured bucket under prefix/. Each LLM log object also copies the caller's identity from the row: user_id, user_name, user_email and client_ip (the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address; the headers are sent by the caller and not verified). client_ip is only recorded when logs_store.capture_client_ip is true. A key is left out when the row has no value. MCP tool log objects carry the whole row, these fields included. Relay log objects hold only the request and response bodies.
3. The database row stores the object key, so the UI and API can fetch the payload on demand.
4. object_storage_exclude_fields lets you skip specific fields from offload (for example, when you do not want to retain raw user prompts at all).
5. object_storage_exclude_request_types lets you skip whole request types from offload (for example, list_models).

## How it works (cont. 1)

> [!NOTE]
>
> Error details stay in the database with three limits:
>
> * Content-hidden logs (content logging disabled with retain_content_in_object_storage on) keep no error details in the database. Their error details are offloaded with the rest of the payload, so these logs are left out of the error type, error code and status code breakdowns.
> * Raw provider bodies that error details carry when raw request/response storage is on are offloaded with the rest of the payload. Only the queryable error fields stay in the database row. Listing error_details in object_storage_exclude_fields keeps the whole value, bodies included, in the database.
> * Logs written by earlier versions with object storage on hold their error details only in object storage. They are not backfilled, so they stay out of the error breakdowns. Opening one of those logs still shows its error details.

Logs support S3, GCS, and Azure Blob Storage. Azure also supports skills files. Azure audit-log archival has not been verified. Local filesystem and data warehouse destinations are not supported.
