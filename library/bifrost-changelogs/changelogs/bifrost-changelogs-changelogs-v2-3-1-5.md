---
title: "v2.3.1: 🐞 Fixed (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐞 Fixed (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-6.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐞 Fixed (cont. 4).

## 🐞 Fixed (cont. 4)

* Keyless Provider Discovery - A custom provider switched from keyed to keyless runs model discovery despite leftover disabled keys, and those keys can be deleted
* Provider Key enabled in config.json - enabled on a provider key in config.json or Helm now persists across restarts, without re-syncing keys that UI edits had turned back on
* MCP Endpoint Slugs - A config.json MCP client without an endpoint_slug keeps its derived slug across re-syncs, so /mcp/<slug> no longer returns 403 after a reboot
* MCP Library Installed Badge - "Installed" is computed server-side over every MCP client, not only the first 100 matched by URL or name
* Code Mode Tool Results - Tools restored from the config store keep their parameters in Starlark stubs, and nested results arrive as structured values: multiple JSON blocks, structuredContent and JSON-in-a-string are decoded
* OAuth Refresh Failures - Token endpoint rejections are classified by OAuth error code, so Slack and Atlassian refresh failures prompt re-auth
* Throughput Metric - Dashboard tokens/sec counts only inference requests, so list_models and similar calls no longer skew it
* Passthrough Logs - Passthrough log keys no longer show "(deleted)", and passthrough streams with no upstream Content-Type are no longer labelled text/plain
* SQLite Log Writes - SQLite SQLITE_BUSY and SQLITE_LOCKED are treated as transient, and a failed batch is retried whole instead of row by row
* Model Catalog Prices - Per-1M token prices show up to 4 decimals, so $0.075 no longer displays as $0.08 (thanks [@Shashank2985](https://github.com/Shashank2985)!)

## 🗄️ Database Migrations

> [!WARNING]
>
> This release includes logstore migrations on the logs table (logs_add_matview_refresh_state_table, logs_add_is_passthrough_column). Adding a column to logs needs a short exclusive lock, which has to wait for in-flight log writes and long-running queries. Deploy during a low-traffic window.

## 🗄️ Database Migrations (cont. 1)

* add\_mcp\_client\_openapi\_spec\_column - Adds openapi_spec to config_mcp_clients. Non-reversible: dropping it would delete the only stored copy of every OpenAPI client's document. Additive; older binaries ignore it.
* add\_mcp\_client\_openapi\_config\_json\_column - Adds openapi_config_json to config_mcp_clients. Non-reversible: dropping it would delete every OpenAPI client's base URL and stored credentials. Additive.
* add\_client\_config\_extra\_fields\_placement\_column - Adds extra_fields_placement (NOT NULL DEFAULT 'body') to config_client. Reversible: rollback drops the column.
* add\_skills\_external\_client\_url\_column - Adds skills_external_client_url to config_client. Non-reversible: dropping it would discard marketplace configuration. Additive.
* backfill\_skills\_external\_client\_url - Copies mcp_external_client_url into skills_external_client_url where it is empty and the value is a public URL. Non-reversible: migrated marketplace configuration is preserved.
* add\_virtual\_key\_metadata\_column - Adds the nullable metadata column to governance_virtual_keys. Non-reversible: dropping it would delete every key's metadata. Additive.
* add\_a2a\_private\_allowlist\_column - Adds a2a_private_allowlist_json to config_client. Reversible: rollback drops the column.
* add\_agent\_destination\_policy\_columns - Adds credential_origins and require_public_target to config_agent_registrations. Non-reversible: removing them would discard security policy. Additive.
* drop\_agent\_registration\_options - Drops tenant and extension_uris from config_agent_registrations. Non-reversible: the removed values cannot be recovered.
  > [!WARNING]
  >
  > This migration drops columns. An older binary running alongside it during a rolling upgrade loses access to those values, and rolling back does not restore them.
* add\_vertex\_use\_session\_routing\_column - Adds vertex_use_session_routing to the provider keys table. Reversible: rollback drops the column.
