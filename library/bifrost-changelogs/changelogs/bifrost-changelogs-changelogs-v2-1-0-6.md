---
title: "v2.1.0: 🗄️ Database Migrations"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🗄️ Database Migrations."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-7.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🗄️ Database Migrations.

## 🗄️ Database Migrations

* backfill\_default\_complexity\_exemplars\_v2 - Rewrites the complexity_semantic_config governance row, appending curated default exemplar phrases and seeding the semantic row on pre-split installs. Non-reversible: appended default phrases cannot be distinguished safely from administrator-owned phrases.
* add\_vk\_rotation\_cooldown\_columns - Adds previous_value, previous_value_hash, previous_value_expires_at, rotated_at and an index to governance_virtual_keys. Reversible: rolls back by dropping the columns.
* add\_vk\_rotation\_cooldown\_client\_column - Adds vk_rotation_cooldown_ns to config_client. Reversible: rolls back by dropping the column.
* drop\_legacy\_oauth\_user\_fk\_constraints - Drops the MCP client and virtual key FK constraints on oauth_user_tokens and oauth_user_sessions. Reversible: recreates the constraints, which can fail if orphan rows accumulated meanwhile.
* add\_virtual\_mcp\_tables - Creates the virtual MCP and VK-to-virtual-MCP tables, adds endpoint_slug and backfills unique slugs. Non-reversible: no rollback is defined.
* add\_video\_resolution\_pricing\_columns - Adds resolution-banded video per-second rate columns to model_pricing. Non-reversible: dropping them would permanently delete custom per-resolution prices; the columns are additive and older binaries ignore them.
* add\_provider\_job\_kind\_columns, swap\_provider\_job\_indexes - Adds kind (default batch) and params to batch_jobs and swaps the identity and sweeper indexes to include kind, concurrently on Postgres. Reversible only while no non-batch jobs or captured params exist; otherwise the rollback refuses to avoid merging job namespaces and discarding pricing basis.
* add\_compat\_azure\_deepseek\_column - Adds compat_azure_deepseek to config_client and sets it true on existing rows. Reversible: rolls back by dropping the column.

## 🗄️ Database Migrations (cont. 1)

* clear\_plugin\_config\_hashes - Blanks config_hash on every plugin row so hash-based reconciliation starts clean. Non-reversible in effect: the rollback is a no-op.
* add\_mcp\_oauth\_token\_status\_reason\_column - Adds status_reason to mcp_oauth_tokens. Reversible: rolls back by dropping the column.
* add\_databricks\_key\_config\_columns - Adds the five databricks_* key columns. Reversible: rolls back by dropping the columns.
* add\_github\_copilot\_config\_columns - Adds the five github_copilot_* key columns. Non-reversible: dropping them would permanently delete stored GitHub App private keys, which GitHub only issues once; the columns are additive and older binaries ignore them.
* add\_mcp\_client\_endpoint\_slug - Adds endpoint_slug to config_mcp_clients and backfills a unique slug for every row, then builds the unique index concurrently. Non-reversible: the column and backfill step has no rollback; the index step drops cleanly.
* add\_allow\_all\_providers\_to\_virtual\_key - Adds allow_all_providers (default false) to governance_virtual_keys. Reversible: rolls back by dropping the column.
* backfill\_vk\_allow\_all\_providers\_hash - Recomputes config_hash for every virtual key. Non-reversible in effect: the rollback is a no-op.
* add\_prompt\_cache\_json\_column - Adds prompt_cache_json to the provider table. Reversible: rolls back by dropping the column.
* Log store - Nine additive migrations (logs_add_complexity_routing_columns, logs_add_session_id_column, logs_add_routing_metadata_column, webhook_deliveries_add_filter_indexes_v1, logs_add_video_debug_column, logs_add_project_columns, mcp_tool_logs_add_project_columns, logs_add_served_model_column, logs_add_tool_call_names_column) add nullable columns to logs and mcp_tool_logs and filter indexes on webhook_deliveries. No backfill, no data rewrite. All reversible: each rolls back by dropping what it added.
