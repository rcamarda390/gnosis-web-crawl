---
title: "v2.0.0: 🗄️ Database Migrations (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🗄️ Database Migrations (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-11.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🗄️ Database Migrations (cont. 3).

## 🗄️ Database Migrations (cont. 3)

* logs\_add\_guardrail\_debug\_column - Adds guardrail_debug to logs. Reversible: drops the added column.
* mcp\_tool\_logs\_add\_redaction\_mapping\_column - Adds the redaction mapping column to MCP tool logs. Non-reversible: rollback is a no-op because dropping the column would permanently destroy reveal data for already-redacted MCP logs.
* logs\_add\_user\_agent\_column - Adds user agent and app columns, their indexes, and a UserAgentMapping table. Reversible: drops the indexes and the mapping table.
* mcp\_tool\_logs\_add\_user\_agent\_column - Adds user agent and app columns plus indexes to MCP tool logs. Reversible: drops both indexes and the app column.
* logs\_recreate\_matviews\_with\_app\_column - Recreates the log materialized views to include the user agent and app columns. Rollback is a no-op because ensureMatViews recreates them on next startup.
* mcp\_tool\_logs\_add\_endpoint\_columns - Adds source, decision, app_key and device_id to MCP tool logs. Reversible: drops all four columns.
* mcp\_tool\_logs\_add\_plugin\_logs\_column - Adds plugin_logs to MCP tool logs. Reversible: drops the added column.
* logs\_add\_video\_edit\_input\_column - Adds video_edit_input to logs. Reversible: drops the added column.
* logs\_add\_upstream\_and\_overhead\_latency\_columns - Adds upstream_latency and overhead_latency to logs. Reversible: drops both columns.
* logs\_add\_batch\_debug\_column - Adds batch_debug to logs. Reversible: drops the added column.
* logs\_add\_cost\_breakdown\_columns - Adds input_cost, output_cost and additional_cost to logs. Reversible: drops the three columns.
* logs\_recreate\_matviews\_with\_cost\_breakdown - Marks the hourly matview for rebuild with the cost split columns; repairMatViewShapes drops and recreates mv_logs_hourly on the next startup. Rollback is a no-op because ensureMatViews recreates it on next startup.
* logs\_add\_overhead\_breakdown\_column - Adds overhead_breakdown to logs. Reversible: drops the added column.

## 🗄️ Database Migrations (cont. 4)

> [!WARNING]
>
> High-throughput deployments: run the logstore migrations during a low-activity window.
>
> Every logstore migration above alters logs or mcp_tool_logs, the two highest-insert tables in Bifrost, and several also build indexes on them. On a busy instance the index builds hold locks that block concurrent log inserts for the duration of the build, and the matview recreations rebuild against the full table. Schedule the upgrade for a low-traffic period, or expect elevated log-write latency and possible request-path backpressure while the migrations run.

> [!WARNING]
>
> merge_oauth_token_tables, drop_oauth_config_pkce_columns and drop_oauth_config_token_id_column transform or remove existing OAuth state and cannot be rolled back. Take a database backup before upgrading, and do not roll the binary back past this release once the migration has run.
