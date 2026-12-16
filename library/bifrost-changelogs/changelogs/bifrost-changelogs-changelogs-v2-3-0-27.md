---
title: "v2.3.0: Log store"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: Log store."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-26.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-28.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: Log store.

## Log store

* logs\_add\_owner\_timestamp\_indexes, logs\_add\_ranking\_name\_timestamp\_indexes - Replace the single-column virtual_key_id, user_id, team_id, selected_key_id, routing_rule_id, customer_id, business_unit_id and project_id indexes on logs (and the owner indexes on mcp_tool_logs) with (column, timestamp) composites. On Postgres a background job builds the composites concurrently and drops each old index only after its composite is valid. Reversible on SQLite. On Postgres the rollback does not restore the old indexes. What changes: a 2.2.6 pod that restarts during the rollout, or after a rollback, rebuilds the old single-column indexes in the background on a large logs table, and 2.3.0 pods then drop them again. What to do: on large Postgres log stores, finish the rollout without restarting old pods, and expect extra index build I/O right after the upgrade.
* agent\_logs\_init - Adds logs.agent_correlation_id, mcp_tool_logs.session_id and mcp_tool_logs.agent_correlation_id, and creates agent_logs. It takes brief locks on logs and mcp_tool_logs, bounded by a 5s lock timeout. Its indexes are built in the background, concurrently on Postgres. Reversible only while the new table and columns are empty.
* agent\_logs\_add\_raw\_payload\_columns - Adds agent_logs.raw_request and raw_response. Non-reversible: the rollback would delete recorded transport bodies.
* logs\_add\_warp\_conversation\_tables - Creates warp_conversations and warp_messages. Reversible only while they are empty.
* logs\_add\_warp\_message\_outcome\_columns - Adds finish_reason, total_tokens, cost and question_json to warp_messages. Reversible only while no outcome is recorded.
* logs\_add\_warp\_conversations\_updated\_at\_index - Concurrent index on warp_conversations(updated_at DESC). Reversible.
* logs\_add\_embedding\_input\_column - Adds logs.embedding_input. Reversible.
* logs\_add\_live\_session\_column - Adds logs.live_session. Reversible.

## Log store (cont. 1)

* Background jobs - The invalid-metadata cleanup and the cached_read_tokens backfill now walk logs in one-hour windows and run once. Completion is recorded in the migrations table as logs_bg_invalid_metadata_cleanup_v1 and logs_bg_cached_read_tokens_backfill_v1.

## 🐙 Closed GitHub Issues

* [#2649](https://github.com/maximhq/bifrost/issues/2649) - \[Feature]: OpenAI Responses API ShellTool not supported
* [#3471](https://github.com/maximhq/bifrost/issues/3471) - \[Bug]: Bedrock Titan embedding concatenates list inputs instead of fanning out - silent corruption and 400 on large batches
* [#3632](https://github.com/maximhq/bifrost/issues/3632) - \[bug]: bedrock - Titan multimodal embedding model rejected as unsupported
* [#6143](https://github.com/maximhq/bifrost/issues/6143) - \[Bug]: data race - fasthttp requestStream released to pool while SSE reader is still inside Read (stream cancellation)
* [#6477](https://github.com/maximhq/bifrost/issues/6477) - \[Bug]: MCP OAuth reauthorization prematurely closes popup on first poll tick and rejects completion with 409 (stale "authorized" status in oauth\_configs)
* [#6612](https://github.com/maximhq/bifrost/issues/6612) - \[Bug]: A single unreachable provider blocks the aggregate GET /v1/models (re-polled live every request; bounded only by the shared request timeout)
* [#6742](https://github.com/maximhq/bifrost/issues/6742) - \[Feature]: Surface DeepSeek's silent model substitution and validate usage completeness on its Anthropic endpoint
* [#6870](https://github.com/maximhq/bifrost/issues/6870) - \[Bug]: Failed live MCP connection checks never trigger the documented reconnect
* [#6885](https://github.com/maximhq/bifrost/issues/6885) - \[Bug]: MCP tool lists never refresh when a server's tool set changes - notifications/tools/list\_changed is ignored, and per-call clients have no refresh path at all
* [#7191](https://github.com/maximhq/bifrost/issues/7191) - \[Bug]: MCP OAuth authorization is lost and manual re-login does not recover it
* [#7233](https://github.com/maximhq/bifrost/issues/7233) - \[Bug]: Direct-only cache response serialization races with core cleanup and can panic
