---
title: "v2.1.0: 🗄️ Database Migrations (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🗄️ Database Migrations (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-8.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🗄️ Database Migrations (cont. 2).

## 🗄️ Database Migrations (cont. 2)

  > [!WARNING]
  >
  > This release adds new columns to the log store. Each ADD COLUMN takes an ACCESS EXCLUSIVE lock on logs, the highest-volume table, and on Postgres the migration waits at most 5 seconds for that lock before failing the boot and retrying on the next one. Upgrade during a low-activity window so the lock is acquired immediately and no queries queue behind it.

  To apply the log store schema ahead of the upgrade, run the statements below against the log store database. They match what the migrator executes, and every statement is idempotent. After the DDL you must also record the nine migration IDs in the migrations table (shown after the SQLite block) so the next boot treats them as applied.

  Postgres:

## 🗄️ Database Migrations (cont. 3)

  ```sql theme={null}
  -- logs_add_complexity_routing_columns
  BEGIN; SET LOCAL lock_timeout = '5s';
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_tier varchar(50);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_mechanism varchar(50);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_score decimal;
  COMMIT;
  -- logs_add_session_id_column
  BEGIN; SET LOCAL lock_timeout = '5s';
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS session_id varchar(255);
  COMMIT;
  -- logs_add_routing_metadata_column
  BEGIN; SET LOCAL lock_timeout = '5s';
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS routing_metadata text;
  COMMIT;
  -- webhook_deliveries_add_filter_indexes_v1 is a no-op on Postgres; its indexes are built concurrently below
  -- logs_add_video_debug_column
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS video_debug text;
  -- logs_add_project_columns
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS project_id varchar(255);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS project_name varchar(255);
  -- mcp_tool_logs_add_project_columns
  ALTER TABLE mcp_tool_logs ADD COLUMN IF NOT EXISTS project_id varchar(255);
  ALTER TABLE mcp_tool_logs ADD COLUMN IF NOT EXISTS project_name varchar(255);
  -- logs_add_served_model_column
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS served_model varchar(255);
  -- logs_add_tool_call_names_column
  BEGIN; SET LOCAL lock_timeout = '5s';
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS tool_call_names text;
  COMMIT;
  -- Indexes Bifrost builds after startup, outside a transaction
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_logs_complexity_tier ON logs(complexity_tier) WHERE complexity_tier IS NOT NULL;
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_logs_complexity_mechanism ON logs(complexity_mechanism) WHERE complexity_mechanism IS NOT NULL;
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_logs_session_id ON logs(session_id) WHERE session_id IS NOT NULL;
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_logs_tool_call_names_arr ON logs USING GIN (string_to_array(tool_call_names, ',')) WHERE tool_call_names IS NOT NULL;
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_logs_project_id ON logs(project_id);
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_mcp_logs_project_id ON mcp_tool_logs(project_id);
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_webhook_deliveries_endpoint_created ON webhook_deliveries(endpoint_id, created_at DESC);
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_webhook_deliveries_outcome ON webhook_deliveries(outcome);
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_webhook_deliveries_event ON webhook_deliveries(event);
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_webhook_deliveries_request_id ON webhook_deliveries(request_id);
  ```
