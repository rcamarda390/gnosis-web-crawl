---
title: "v2.9.0: 🗄️ Database Migrations (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.9.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.9.0: 🗄️ Database Migrations (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0-4.md
---

# v2.9.0

> Source: https://docs.getbifrost.ai/changelogs/v2.9.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.9.0: 🗄️ Database Migrations (cont. 1).

## 🗄️ Database Migrations (cont. 1)

* add\_object\_storage\_tags\_json\_column - Adds object_storage_tags_json to config_client. Reversible: rollback drops the column.
* add\_relay\_routes\_table - Creates config_relay_routes and copies each relay's routes into it with stable IDs. Reversible: rollback folds the routes back into each relay's config and drops the table.
* add\_relay\_grant\_routes\_column - Adds routes to governance_virtual_key_relay_grants. Reversible: rollback drops the column.
* widen\_batch\_jobs\_id\_and\_batch\_id - Postgres only. Changes batch_jobs.id and batch_jobs.batch_id to text. Non-reversible: narrowing the columns would cut stored job IDs.
* add\_avatar\_pricing\_columns - Adds the avatar pricing columns to governance_model_pricing. Non-reversible: dropping the columns would delete every avatar rate an operator has set, and avatar time would bill at \$0. The columns are additive, so older binaries ignore them.
* add\_raw\_request\_response\_mode\_column - Adds raw_request_response_mode to the providers table. Reversible: rollback drops the column.
* add\_safeguards\_classifier\_columns - Adds safeguards_classifier to config_client and the providers table. Reversible: rollback drops both columns.
* logs\_add\_object\_store\_id\_column - Adds object_store_id to the log tables. Reversible: rollback drops the column. It refuses while any row still has a value recorded.
* relay\_logs\_widen\_job\_id - Changes relay_logs.job_id to text. Non-reversible: narrowing the column would cut recorded job IDs.
* logs\_add\_safeguards\_column - Adds safeguards to logs. Reversible: rollback drops the column. It refuses while any row still has a value recorded.

Core

1.19.0

## 🗄️ Database Migrations (cont. 2)

* feat: gateway review for the Anthropic safeguards field on providers without native support. A two-stage classifier reviews each tool call and returns safeguard_results for unary, streaming and async requests. Classifier calls cannot run MCP, injected or agent tools.
* feat: Fireworks Rune decisions through the native POST /v1/systemone endpoint
* feat: per-provider raw_request_response_mode with an errors_only option that captures raw payloads only for failed provider attempts
* feat: Bedrock list models includes cross-region inference profile IDs from ListInferenceProfiles
* feat: anthropic - /anthropic/v1/models returns a catalog description and a cleaner display_name for each model, and merges rows that share an ID after the provider prefix is removed
* feat: Vertex Gemini 3+ streams function call arguments piece by piece. eager_input_streaming: false on every function tool opts out.
* feat: relay routes carry stable IDs, and relay permits are route-aware
* fix: Codex multi-agent subagents no longer spawn with no task on Gemini and Claude parents. encrypted_function_args is sent only to OpenAI.
* fix: Gemini and Vertex Responses turns that end on a function call report tool_calls instead of stop
* fix: /genai returns bare function call IDs with the signature only in thoughtSignature. This fixes the Gemini CLI ENAMETOOLONG crash.
* fix: Gemini videoMetadata clip offsets decode from duration strings. Vertex no longer downloads YouTube URLs. New provider-neutral video_metadata field.
* fix: Databricks Gemini 3 thought signatures round-trip on tool calls
* fix: vLLM and vLLM-based custom providers get replayed reasoning under the reasoning key
* fix: streams the provider fails are no longer billed for earlier partial usage
* fix: Azure Voice Live avatar time is metered and priced per second instead of billing \$0
* fix: relay job IDs are no longer capped at 160 bytes

Framework

1.16.0
