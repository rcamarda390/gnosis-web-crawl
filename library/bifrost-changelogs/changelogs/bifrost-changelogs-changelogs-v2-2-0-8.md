---
title: "v2.2.0: 🐞 Fixed (cont. 8)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐞 Fixed (cont. 8)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-9.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐞 Fixed (cont. 8).

## 🐞 Fixed (cont. 8)

* Mid-Conversation System Messages Broke Prompt Caching - Mid-conversation role: "system" messages are inlined in place as <system-reminder> user turns on every converter with a top-level system field: Bedrock Converse (Responses and Chat Completions), Gemini Chat Completions, and the Anthropic wire shape used by DeepSeek, Fireworks and SGL. Previously only Claude on Bedrock and Anthropic inlined; everything else hoisted each reminder into the top-level system block. Claude Code appends a trailing <total_tokens> reminder after every turn, so the hoisted block grew the front of the prompt each turn and prefix-based caches reported a full cache write and zero cache reads on every turn
* Unsupported reasoning.context Rejected the Request - A reasoning.context value the target model does not accept is dropped on the OpenAI and Azure Responses path, so all_turns on the original gpt-5 family including gpt-5-pro, gpt-5.1 to gpt-5.3 and the o-series runs under the model's own current_turn default instead of failing with Unsupported value. gpt-5.4, gpt-5.5 and gpt-5.6 keep it. Accepted values come from the datasheet row supported_reasoning_contexts
* ClickHouse Retention Filled Replica Disks - ClickHouse log store deletes no longer run as heavyweight ALTER TABLE ... DELETE mutations. The retention cleaner issued one per 100 rows, each rewriting the whole current-month part, and the once-a-minute stale-processing sweeps issued one per table unconditionally. Every delete is now a single lightweight DELETE FROM ... WHERE per run, skipped when nothing matches. The table TTL derived from logs_store.retention_days is reconciled on every startup with a metadata-only MODIFY TTL, so changing the value reaches existing tables; 0 leaves an existing TTL untouched

## 🐞 Fixed (cont. 9)

* Governance Cleanup Dump Race - UsageTracker.Cleanup() took its final budget and rate-limit snapshots before stopping the periodic reset worker, so trackerCancel() could cancel an in-flight dump and fail with context canceled. The worker is now cancelled and awaited before the final dumps, a queued ticker event cannot start another reset cycle during shutdown, and context.Canceled is treated as expected only when the tracker context was actually cancelled (thanks [@Constantine3](https://github.com/Constantine3)!)
* OAuth Refresh Failed for Public Clients - Public OAuth2 clients registered against servers that only support token_endpoint_auth_method: none have no client secret, and unconditionally setting client_secret= in the refresh POST body sent an empty client_secret_post attempt. Strict authorization servers answered invalid_client, flipping the token row to needs_reauth even though the refresh token was valid. The parameter is now omitted when the secret is empty, matching the PKCE code-exchange path
* Complexity Router Skipped Continuation Turns - When a turn is a continuation, such as a tool result following a prior user message, the complexity router discarded the extracted input and skipped classification entirely if no active session was found, leaving new or recovered sessions without a tier. Continuation turns now keep the populated ComplexityInput and fall back to classifying the recovered LastUserText; the skip path applies only when that is also empty
* Runtime Responses-Compat Routing - Bedrock runtime models that serve the Responses API are routed to it through a dedicated surface resolver rather than falling back to Converse
