---
title: "v2.3.0: ✨ Features (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-3.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 1).

## ✨ Features (cont. 1)

* Warp AI Assistant (alpha) - Warp (formerly Odin) is a new in-dashboard agent that answers questions about the deployment's logs, spend, latency and governance in plain language, using read-only tools (query_logs, count_logs, get_log_detail, get_request_trace, query_metrics, query_usage_by, query_model_performance, render_chart, describe_filter_space, describe_virtual_key, describe_user_limits, ask_user). It asks multiple-choice clarifying questions, draws inline charts, links to matching rows on the Logs page, resolves "today", "yesterday" and bare dates in the asker's time zone, and filters by agent name and x-bf-agent-correlation-id. Admins set a default model plus up to 20 more models users can switch between, temperature, reasoning_effort and max iterations (2 to 20) at /api/warp/config; chat streams from /api/warp/chat with history under /api/warp/conversations (100-conversation cap). Warp calls the gateway in-process, its calls are logged and governed under the app name Warp, signed-in users without an access profile are served, and it only reads rows the asker may see. Governance refusals return their own error codes (access_denied, budget_exceeded, rate_limited, model_blocked), and the chat panel is a resizable dock. Gated by the warp feature flag, on by default in OSS and off by default in Enterprise
* Warp Semantic Log Search - Completed LLM logs can be embedded into a vector store so Warp's semantic_search_logs finds conversations by meaning. The embedding provider, model, dimension and namespace are set in Warp settings; new logs are indexed live, and older logs by a resumable, concurrent background backfill (/api/warp/log-index/backfill, /backfill/status, /backfill/cancel, /api/warp/log-index/status). Restricted callers get results prefiltered to rows they can see, the similarity threshold is one 0 to 1 scale on every vector store (default 0.5, Weaviate included), and a finished backfill is hidden once the embedding space changes

## ✨ Features (cont. 2)

* GPT Live Sessions - Bifrost now proxies OpenAI GPT Live sessions over WebSocket and WebRTC at /v1/live/sessions, with a sideband /v1/live/sessions/{session_id}/attach WebSocket and recording downloads at /v1/live/sessions/{session_id}/content (logged as live_content). Voice time is billed in 30-second windows from input_cost_per_second on a live pricing row and backend Responses calls are billed per turn, with governance checked at each window and one session log row carrying transcript, delegations and costs. Live has its own live allowed request type (realtime does not imply it). Sessions are bound to the virtual key that opened them, keys are picked only from those governance allows, later billing units on an excluded key return 403, and sideband attachments run through the plugin pipeline as live_sideband with their own log row. Failed backend delegations are recorded on the delegation instead of failing the session, an upstream that ends without session.closed gives the client 502 server_error, a failed WebRTC setup still records the 15-second minimum, x-bf-direct-key works on WebSocket upgrades, and ?provider= or x-model-provider picks the provider on attach and content routes
* Cloudflare Workers AI Provider - New first-party cloudflare provider for chat completions (streaming included), Responses, embeddings and model listing against Workers AI. Every key needs cloudflare_key_config.account_id (supports env. references); the base URL defaults to https://api.cloudflare.com/client/v4. Clef decision models (clef, clef-flash) are served natively on /v1/decisions with image input, and the Cloudflare {result, success, errors} envelope is unwrapped. A migration dialog in the UI moves an existing custom provider named cloudflare onto the new provider
