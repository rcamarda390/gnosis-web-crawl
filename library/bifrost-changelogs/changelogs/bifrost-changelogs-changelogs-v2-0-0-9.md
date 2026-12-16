---
title: "v2.0.0: 🗄️ Database Migrations (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🗄️ Database Migrations (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-8.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-10.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🗄️ Database Migrations (cont. 1).

## 🗄️ Database Migrations (cont. 1)

* add\_mcp\_client\_pending\_oauth\_config\_json\_column - Adds pending_oauth_config_json to config_mcp_clients. Reversible: drops the added column.
* merge\_oauth\_token\_tables - Consolidates oauth_tokens and oauth_user_tokens into mcp_oauth_tokens. Non-reversible: rollback deliberately leaves mcp_oauth_tokens in place, because every OAuth read and write targets it from this migration onward and dropping it would destroy any token created or refreshed since, forcing every holder to re-authorize.
* create\_mcp\_oauth\_flows\_table - Creates mcp_oauth_flows to track in-flight OAuth flows. Reversible: drops the new table.
* drop\_oauth\_config\_pkce\_columns - Drops CSRF state, PKCE verifier and expires_at from the OAuth config table now that they live on mcp_oauth_flows. Non-reversible: forward-only, the dropped values were per-flow ephemeral and re-adding empty columns would restore nothing.
* drop\_oauth\_config\_token\_id\_column - Drops token_id. Non-reversible: forward-only, it was a pure FK shortcut now reachable via (oauth_config_id, auth_mode).
* add\_mcp\_admin\_auth\_mode\_indexes - Adds admin partial unique indexes on mcp_oauth_tokens and mcp_per_user_header_credentials. Reversible: drops both indexes.
* add\_mcp\_client\_token\_exchange\_json\_column - Adds token_exchange_json to config_mcp_clients. Reversible: drops the added column.
* add\_needs\_session\_stickiness\_column - Adds needs_session_stickiness to config_mcp_clients. Reversible: drops the added column.
* add\_bedrock\_endpoints\_columns - Adds Bedrock VPC endpoint columns to the keys table. Reversible: drops the added columns.
* add\_cost\_per\_request\_pricing\_column - Adds cost_per_request to model pricing. Reversible: drops the added column.
* add\_notifications\_table - Creates the notifications table for the dashboard notification center. Reversible: drops the table.

## 🗄️ Database Migrations (cont. 2)

* add\_batch\_jobs\_table - Creates batch_jobs with a unique (provider, batch_id) identity index, a sweeper scan index and a runner-id index. Reversible: drops the table.
* add\_image\_megapixel\_tier\_pricing\_columns - Adds the five output_cost_per_image_above_{4,8,16,32,64}_megapixels columns to model pricing. Reversible: drops the added columns.
* add\_input\_cost\_per\_query\_column - Adds input_cost_per_query to model pricing for rerank. Reversible: drops the added column.
* add\_ultrafast\_pricing\_columns - Adds the four *_ultrafast token rate columns to model pricing. Reversible: drops the added columns.
* add\_image\_size\_quality\_pricing\_columns - Adds the 14 per-size and size+quality image output rate columns to model pricing. Reversible: drops the added columns.
* add\_batch\_jobs\_attribution\_columns - Adds user_id, team_id, customer_id and source_log_id to batch_jobs plus a user_id index. Reversible: drops the index and the four columns.

logstore:
