---
title: "v2.4.0: 🐞 Fixed (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐞 Fixed (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-7.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐞 Fixed (cont. 4).

## 🐞 Fixed (cont. 4)

* Materialized View Refreshes - Dashboard materialized view maintenance no longer keeps running on Postgres after the pod that started it is gone
* Config Reload - A config.json without a complexity classifier keeps the runtime classifier on reload, and SQLite client-config writes are serialized
* npx Checksum - The npx launcher verifies the downloaded gateway binary's checksum before running it
* UI - The date range picker uses the active timezone, the default cache key and vector store namespace can be cleared, MCP log links open a log outside the loaded page, and the MCP registry OAuth callback page is redesigned

## 🗄️ Database Migrations

* add\_client\_config\_skip\_access\_profile\_user\_virtual\_key\_lifecycle\_columns - Adds two client config columns that control access-profile user virtual key creation and deletion. Reversible: rolls back by dropping both columns.
* add\_passthrough\_json\_column - Adds the per-provider passthrough route allowlist. Non-reversible: dropping it would delete every provider's passthrough allowlist.
* add\_warp\_topic\_discovery\_min\_requests\_column - Adds the Warp topic discovery threshold. Reversible: without the column discovery runs at the default.
* add\_azure\_use\_speech\_endpoints\_column - Adds the Azure key use_speech_endpoints flag. Reversible: rolls back by dropping the column.
* add\_azure\_use\_voice\_live\_endpoints\_column - Adds the Azure key use_voice_live_endpoints flag. Reversible: rolls back by dropping the column.
* add\_sagemaker\_key\_columns - Adds the SageMaker key config columns. Reversible: rolls back by dropping the columns.
* widen\_oauth2\_client\_id\_columns - Widens OAuth client_id columns beyond varchar(255) for CIMD URLs. Non-reversible: longer client IDs may already be stored.
* add\_oauth2\_refresh\_token\_client\_display\_name\_column - Adds a client display name to OAuth refresh tokens. Reversible: rolls back by dropping the column.
* add\_mcp\_max\_protocol\_version\_columns - Adds the global and per-server MCP protocol cap. Non-reversible: dropping the columns would delete every configured cap.
* add\_mcp\_client\_discovered\_resources\_prompts\_columns - Stores discovered MCP resources, resource templates and prompts. Reversible: rolls back by dropping the columns.
* add\_mcp\_client\_expose\_lists\_columns - Adds prompts_to_expose and resources_to_expose. Non-reversible: dropping the allow-lists would expose every prompt and resource they restrict.
* add\_oauth\_issuer\_binding\_columns - Binds MCP OAuth credentials to their issuing authorization server. Reversible: rolls back by dropping the columns.

## 🗄️ Database Migrations (cont. 1)

* add\_mcp\_client\_discovered\_tool\_details\_column - Stores discovered MCP tool titles, icons and output schemas. Reversible: rolls back by dropping the column.
* add\_relays\_tables - Creates the relay, route and virtual key grant tables. Non-reversible: dropping them would delete relay endpoints, their credentials and virtual key grants.
* add\_video\_token\_pricing\_column - Adds output_cost_per_video_token. Non-reversible: dropping it would delete custom per-token video prices and bill token-metered video at \$0.
* add\_voice\_live\_pricing\_columns - Adds Azure Voice Live pricing columns. Non-reversible: dropping them would delete every Voice Live rate an operator set.
* logs\_add\_warp\_topic\_tables - Creates the Warp topic, assignment and unmatched tables in the log store. Non-reversible once populated: topics outlive the requests they were built from and cannot be rebuilt from the logs.
* logs\_add\_warp\_vector\_deletes\_table - Creates the pending vector deletes table. Non-reversible while it holds rows: they list deleted logs whose vectors are still in the vector store.
* mcp\_tool\_logs\_add\_method\_column - Adds method to MCP tool logs for prompt and resource reads. Reversible: rolls back by dropping the column.
* add\_relay\_logs\_table - Creates the relay logs table (also created in ClickHouse). Non-reversible: it holds recorded call history and charges.

All new migrations only add columns or tables, so older binaries ignore them during a rolling upgrade.
