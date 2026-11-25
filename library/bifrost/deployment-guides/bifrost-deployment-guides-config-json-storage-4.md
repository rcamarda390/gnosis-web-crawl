---
title: "Storage: ClickHouse (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: ClickHouse (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-5.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: ClickHouse (cont. 2).

## ClickHouse (cont. 2)

```sql theme={null}
GRANT SELECT, INSERT, ALTER, CREATE TABLE ON bifrost.* TO bifrost_user;
GRANT SELECT ON system.tables TO bifrost_user;
GRANT SELECT ON system.columns TO bifrost_user;
GRANT SELECT ON system.data_skipping_indices TO bifrost_user;

-- Only when `cluster` is set
GRANT CLUSTER ON *.* TO bifrost_user;
```

Replace bifrost with your database and bifrost_user with your user.

| Privilege | Used for |
| - | - |
| SELECT, INSERT | Reading and writing logs |
| CREATE TABLE | Creating tables at startup |
| ALTER | Adding columns and skip indexes, updating the table TTL, and deleting logs |
| SELECT on system.tables, system.columns, system.data_skipping_indices | Schema checks during startup migrations |
| CLUSTER | Running DDL ON CLUSTER. Needed only when cluster is set |

> [!NOTE]
>
> Managed services such as ClickHouse Cloud do not let a user read system tables without an explicit grant. A missing grant fails startup with Not enough privileges ... SELECT ON system.data_skipping_indices.
>
> The user's settings profile must not be readonly. Bifrost sets query settings such as final, mutations_sync and max_query_size on its connections.

## Disabled

```json theme={null}
{
  "logs_store": {
    "enabled": false
  }
}
```

## Log Retention

Set retention_days to automatically purge old log entries. 0 disables retention-based cleanup.

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": { "...": "..." },
    "retention_days": 90
  }
}
```

#### Disk space on PostgreSQL

Retention deletes expired rows every hour. PostgreSQL keeps the space of deleted rows inside the table and reuses it for new logs once autovacuum has processed them, so with retention on, the tables stay near their steady-state size instead of growing. Bifrost sets autovacuum_vacuum_scale_factor = 0.01 and autovacuum_vacuum_threshold = 10000 on logs, mcp_tool_logs, relay_logs, warp_topic_assignments and warp_topic_unmatched, so autovacuum runs after about 1% of a table is dead rows instead of PostgreSQL's default 20%. The migration replaces any per-table values for these two parameters that you set yourself, and rolling it back resets them to the server defaults. Reapply your own values after upgrading if you tuned these tables by hand.

The tables do not shrink on their own. To give space back to the filesystem after lowering retention_days or after a large backlog, use [pg_repack](https://github.com/reorg/pg_repack). It rewrites a table while reads and writes continue, taking an exclusive lock only briefly at the start and the end. If a long query holds the table when it needs that lock, by default it cancels the query after --wait-timeout and then disconnects the blocking session; pass --no-kill-backend to skip the table instead. It needs the pg_repack extension installed in the database and free disk space of about twice the table and its indexes. Avoid VACUUM FULL on a running deployment: it locks the table for the whole rewrite, so log writes and dashboard queries wait until it finishes.
