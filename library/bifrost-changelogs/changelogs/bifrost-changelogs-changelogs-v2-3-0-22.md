---
title: "v2.3.0: 🐞 Fixed (cont. 13)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 13)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-21.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-23.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 13).

## 🐞 Fixed (cont. 13)

* Batch ID on Settlement Spans - Settlement spans emitted for batch requests now carry the batch ID, so settled cost can be tied to its batch
* Custom Tool Calls in Traces and Logs - custom_tool_call, local_shell_call and code_interpreter_call inputs are now recorded in traces and log tool calls instead of being dropped
* Telemetry metrics\_enabled in config.json - The telemetry plugin's metrics_enabled (default true; false stops serving /metrics) is now accepted by the config.json schema
* Postgres Scale Fixes - Fixes for deployments with hundreds of millions of logs and 100k users and virtual keys: chunked multi-row log inserts, id lists bound as one parameter, owner/time composite indexes, retention deleting in 5000-row batches (MCP tool logs included), keyset paging for cost recalculation, bounded ranking name lookups, schema-scoped index checks, set-based MCP and provider cleanup, and governance dumps that write only changed budget and rate-limit rows. Log pages show 10,000+ when the total is capped
* Postgres Log Batches with Binary Content - A single log with a NUL byte, invalid UTF-8 or a JSON escape jsonb rejects no longer fails the whole batch insert. Text columns are sanitized before the write (a NUL-only value is stored as U+FFFD), binary bodies (audio passthrough, multipart uploads, Bedrock event streams) are stored as <binary content omitted: N bytes>, and large-response previews end on a character boundary so Postgres no longer rejects the batch with SQLSTATE 22021
* Postgres Log Writes on Connection Errors - When Postgres is unreachable, a failed log batch is retried whole up to 3 times with backoff instead of fanning out into row-by-row inserts, which backed up the write queue and grew memory. Row-level data errors still fall back to per-row inserts
* No Lost Logs for Slow Requests - A request idle past the pending-log TTL no longer loses its log: the input is persisted as a processing row before eviction, and the late response updates that row

## 🐞 Fixed (cont. 14)

* Log Writes During Logstore Migrations - While one node holds the Postgres logstore migration lock, log writers on other nodes hold their batches (up to 2 minutes) instead of queueing behind the ALTER TABLE and stalling the cluster
* Faster Startup Migrations - Config store and logs store startup now runs only pending migration steps instead of re-running every step's bookkeeping, which took minutes against a remote Postgres
* SQLite "database is locked" on Writes - Config store transactions on SQLite now take the write lock at BEGIN, so a write that follows a read waits out the busy timeout instead of failing at once, for example right after startup while the pricing sync is writing
* ClickHouse Large Team Scopes - Team-scoped users with large teams no longer get Max query size exceeded on every logs chart. Bifrost now sends ClickHouse max_query_size, configurable as logs_store.config.max_query_size in bytes (Helm storage.logsStore.clickhouse.maxQuerySize)
* ClickHouse Millisecond Precision - ClickHouse time-window filters and the logs keyset cursor now keep millisecond precision. Bounds were truncated to the second, so paging could loop forever or skip rows, which affected cost recalculation and backfills
* ClickHouse Log List Payloads - The ClickHouse log list no longer returns full input histories; input_history and responses_input_history are truncated to the last message, as on Postgres and SQLite (thanks [@ege-arhan](https://github.com/ege-arhan)!)
* Log Filters Match Multi-Owner Rows - Team, customer and business unit log filters now match the same rows the dimension rankings count on ClickHouse and SQLite
* Error Breakdowns with Object Storage - With object storage on, error_details stays in the database instead of being offloaded, so error type, error code and status code rankings and filters work again
