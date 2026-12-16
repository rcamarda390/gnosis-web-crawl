---
title: "v2.1.0: ✨ Features (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: ✨ Features (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-3.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: ✨ Features (cont. 2).

## ✨ Features (cont. 2)

* Allow All Providers on Virtual Keys - allow_all_providers on virtual keys, projects and access profiles grants every configured provider, including ones added later, without listing them in provider_configs. Explicit provider entries still apply their model lists, and budgets and rate limits are unchanged. Exposed in the VK sheet, the API, config.json and Helm. A VirtualKeyPruneGuard stops config.json reconciliation from pruning access-profile-owned keys
* Prompt Cache Auto-Injection - New provider prompt_cache block (auto_inject, ttl, cache_control_injection_points) synthesizes cache breakpoints for clients that send none, so agentic clients like Codex stop paying the cache-write rate every turn. Off by default, capped at four markers, never touches caller-supplied markers, overridable per request with x-bf-prompt-cache-auto-inject. Edited from a new Prompt Caching tab in the provider sheet and extended to the gpt-5.6 family (prompt_cache_breakpoint plus explicit cache mode)
* Azure DeepSeek Chat Completions Routing - Responses requests to Azure DeepSeek models from coding harnesses are routed to Chat Completions because the DeepSeek Responses endpoint rejects reasoning.effort; models without a Responses endpoint fall back the same way, including on Bedrock Mantle. Controlled by compat.azure_deepseek (default true). The compat plugin also logs every dropped parameter and request-type conversion as structured per-request log entries
* Native Passthrough Redaction - Guardrail PII redaction now applies to Anthropic Messages and Gemini GenAI passthrough traffic, rewriting only content-bearing fields, and to native SSE streams through a paused-buffer codec that rewrites content_block_delta text before release

## ✨ Features (cont. 3)

* Video Job Accounting - Async video generation is billed at settlement: a settler polls jobs to a terminal state, prices from captured params or provider-reported dimensions with new resolution-banded per-second rates (480p, 720p, 1024p, 1080p, 4k), records failures at zero and parks unpriceable jobs for backfill. The batch_jobs table is generalised into a provider job table with kind and params columns, and the log detail sheet gains a Video Details block
* Webhook Deliveries Page - GET /api/webhooks/deliveries searches delivery history across all endpoints by endpoint, event, outcome, status class, request or delivery ID and time window, paginated by delivery group. A Webhooks → Deliveries page adds filters, live polling, manual redelivery and deep links from each endpoint, with a topbar breadcrumb trail
* Request ID Lookup and Period Comparison in Logs - Logs, stats and histogram endpoints accept an exact request_id that bypasses the time window; the search box auto-detects a UUID or id: prefix. GET /api/logs/stats?compare_to_previous=true returns the previous period, powering a segmented metric strip with sparklines and change badges
* Hidden Request Types - logs_store.hidden_request_types (Helm storage.logsStore.hiddenRequestTypes) hides whole request types such as count_tokens from every log read path without affecting writes, cost recalculation or access control; shown read-only under Config → Logging
* Tool Call Names Filter - Logs gain a tool_call_names column, recorded even when content logging is off, with a matching filter on the logs and histogram endpoints and in the logs sidebar
* Served and Canonical Model in Logs - The model the provider actually served is persisted as served_model and shown when it differs from the request, and the logs model column displays the canonical name with the requested name as fallback
