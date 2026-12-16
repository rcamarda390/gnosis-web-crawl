---
title: "v2.1.0: 🐞 Fixed (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: 🐞 Fixed (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-6.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: 🐞 Fixed (cont. 2).

## 🐞 Fixed (cont. 2)

* Vertex GenAI Model Names - Vertex GenAI resource model names are normalised to bare IDs for governance and key selection
* Allowed Models Wildcard - allowed_models: ["*"] no longer returns model_blocked when the live list-models store is empty for a provider
* OpenRouter Prompt Caching on Responses - cache_control breakpoints are translated correctly for OpenRouter Claude models on the Responses API
* Plugin Config Reverted on Restart - Plugin config edited via UI or API is no longer reverted from config.json on restart under source_of_truth: split; see Plugin Config Hash Reconciliation
* Realtime Observability and Auth - WebSocket Responses turns emit llm.call spans, realtime auth survives KV replication, and realtime WebSocket and WebRTC routes honour enforce_auth_on_inference
* Budget State Preserved Across Edits - Changing a budget's reset frequency or fiscal-quarter setting no longer resets accumulated usage or drops quarter_start_month, new model budgets start empty, and budget IDs survive edits
* Routing Rule Persistence - Stale routing rules are deleted inside the merge transaction to avoid priority collisions, and rule reads honour the row-visibility query scope
* created\_at Preserved on Sync - created_at survives config sync and updates for budgets, rate limits, teams, customers, model configs, pricing overrides, routing rules and plugins
* Vault Encryption Deadlocks at Boot - Rows are encrypted one per transaction with cursor pagination and concurrent vault writes, preventing deadlocks and boot hangs
* MCP Client Deletion - Legacy FK constraints on oauth_user_tokens and oauth_user_sessions are dropped so deleting an MCP client no longer fails, and the client ID is resolved before vault hooks run
* SSRF Hardening for MCP - Unauthenticated callers cannot register stdio MCP clients or private addresses, all MCP HTTP clients dial through the SSRF guard, and the Teredo prefix is blocked

## 🐞 Fixed (cont. 3)

* Rate Limits on Model-less Passthrough - Rate limits apply to passthrough requests that carry no model
* Redis Semantic Cache - Hex value fields are handled and the score filter is removed from the Redis store
* Prompt Child Scoping - Prompt child reads and writes are scoped to their parent prompt
* Billed Usage on Failed Requests - Tracing emits billed token and cost attributes on failed requests (thanks [@vdemonchy](https://github.com/vdemonchy)!)
* File Response MIME Type - File responses carry the MIME type
* Logs Filter Search Case - Filter data search is case-insensitive on SQLite, Postgres and ClickHouse
* UI Fixes - Logout no longer cascades into 401s, the OSS build declares VKCreationPolicyResponse (thanks [@markdawson](https://github.com/markdawson)!), virtual key loading state is consistent, managed VK state uses the server flag, and background polling pauses while an edit sheet is open
* Dependency and Security Updates - Dependabot and CodeQL fixes across modules
