---
title: "v2.1.0: 🗄️ Database Migrations (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🗄️ Database Migrations (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-9.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🗄️ Database Migrations (cont. 4).

## 🗄️ Database Migrations (cont. 4)

  SQLite (no IF NOT EXISTS on ADD COLUMN; skip any column that already exists):

  ```sql theme={null}
  ALTER TABLE logs ADD COLUMN complexity_tier varchar(50);
  ALTER TABLE logs ADD COLUMN complexity_mechanism varchar(50);
  ALTER TABLE logs ADD COLUMN complexity_score real;
  ALTER TABLE logs ADD COLUMN session_id varchar(255);
  CREATE INDEX IF NOT EXISTS idx_logs_session_id ON logs(session_id) WHERE session_id IS NOT NULL;
  ALTER TABLE logs ADD COLUMN routing_metadata text;
  CREATE INDEX IF NOT EXISTS idx_webhook_deliveries_endpoint_created ON webhook_deliveries(endpoint_id, created_at DESC);
  CREATE INDEX IF NOT EXISTS idx_webhook_deliveries_outcome ON webhook_deliveries(outcome);
  CREATE INDEX IF NOT EXISTS idx_webhook_deliveries_event ON webhook_deliveries(event);
  CREATE INDEX IF NOT EXISTS idx_webhook_deliveries_request_id ON webhook_deliveries(request_id);
  ALTER TABLE logs ADD COLUMN video_debug text;
  ALTER TABLE logs ADD COLUMN project_id varchar(255);
  ALTER TABLE logs ADD COLUMN project_name varchar(255);
  ALTER TABLE mcp_tool_logs ADD COLUMN project_id varchar(255);
  ALTER TABLE mcp_tool_logs ADD COLUMN project_name varchar(255);
  ALTER TABLE logs ADD COLUMN served_model varchar(255);
  ALTER TABLE logs ADD COLUMN tool_call_names text;
  ```

  Then record the migrations in the log store's migrations table (Postgres and SQLite). Run in this order. On SQLite use CURRENT_TIMESTAMP instead of NOW():

## 🗄️ Database Migrations (cont. 5)

  ```sql theme={null}
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_complexity_routing_columns', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_session_id_column', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_routing_metadata_column', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'webhook_deliveries_add_filter_indexes_v1', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_video_debug_column', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_project_columns', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'mcp_tool_logs_add_project_columns', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_served_model_column', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  INSERT INTO migrations (id, sequence, applied_at, status) SELECT 'logs_add_tool_call_names_column', COALESCE(MAX(sequence), 0) + 1, NOW(), 'success' FROM migrations;
  ```

  ClickHouse has no migration ledger; Bifrost reconciles missing columns on boot with ADD COLUMN IF NOT EXISTS (add ON CLUSTER when configured):

## 🗄️ Database Migrations (cont. 6)

  ```sql theme={null}
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_tier Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_mechanism Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS complexity_score Nullable(Float64);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS session_id Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS routing_metadata String;
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS video_debug String;
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS project_id Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS project_name Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS served_model Nullable(String);
  ALTER TABLE logs ADD COLUMN IF NOT EXISTS tool_call_names Nullable(String);
  ALTER TABLE mcp_tool_logs ADD COLUMN IF NOT EXISTS project_id Nullable(String);
  ALTER TABLE mcp_tool_logs ADD COLUMN IF NOT EXISTS project_name Nullable(String);
  ```
