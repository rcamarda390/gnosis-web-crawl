---
title: "Proxy Server: POST /v1/compress (cont. 17)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 17)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-20.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-22.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 17).

## POST /v1/compress (cont. 17)

| Field | Description |
| --- | --- |
| body | The complete provider request: every pass-through field, final messages (the same list as top-level messages) and final tools. Never contains config, gateway or token_budget. Forward it as-is. |
| headers | Request headers the gateway must set on the provider request (name → value), on the original forward and on every redrive. {} when nothing is needed. Produced by turn hooks through TurnContext.provider_headers: only allow-listed names are honoured (today anthropic-beta), and anthropic-beta is merged behind the client's value from gateway.request_headers (deduplicated, client tokens first — the same merge the proxy path uses for every Headroom-required beta). The tool-search extension's native tier uses it for advanced-tool-use-2025-11-20. Fail-open answers always carry {}. |
| turn_id | Handle for the response half. Always present, but a turn is only *registered* — and worth posting back — when obligations is non-empty. |
| route | Advisory. provider is inferred from the model name (anthropic for names containing claude or anthropic, else openai) unless a routing extension published advice; when it did, its model is also written into body.model, so route.model and body.model never disagree. service_tier echoes the request. Headroom never switches the upstream itself. |
| obligations | redrive — a transform ran whose reload step needs the response; post response to /v1/compress/response and honour redrive answers. relay_usage — you offered can_relay_response; post status and usage when the provider answers. |
| gateway | Echo of the capabilities Headroom honoured. |
| wire_shape | The request shape Headroom read: gemini, converse, openai_responses, or messages (Chat Completions or Anthropic). body comes back in that shape. A caller that sent a native body and gets anything else, or no field (older Headroom), should forward its original body. |

## POST /v1/compress (cont. 18)

Fail-open answers (bypass header, empty messages, stateless timeout) carry the same six keys with your original body, obligations: [] and headers: {}.

Savings on a gateway answer. The token counts follow the proxy path, so a gateway can report the same figure /stats does. When compaction shortened tools, tokens_before and tokens_after also count the tool definitions before and after it, so tokens_saved includes the compaction saving. Two more fields carry the tool definitions kept out of the context, which no message count sees; both are absent on fail-open answers:

| Field | Description |
| --- | --- |
| tool_tokens_saved | Tool-search deferral plus tools a turn hook removed, net (tool_search_deferred_tokens after reconciliation + turn_hook_tools_saved_tokens after netting against message growth). tokens_saved + tool_tokens_saved is the /stats headline for the turn. |
| tool_tokens_deferred | The deferral share of tool_tokens_saved. /stats books it as estimated: a deferred tool the model loads later is billed after all. Subtract it for a figure of measured savings only. |

When relay_usage is owed, the turn's /stats record is deferred until the response half arrives with billed input and output, cache counts, provider status and latency; a turn that never comes back is recorded as-is when it expires. Pending turns live HEADROOM_GATEWAY_TURN_TTL_SECONDS (default 120, refreshed on every redrive), at most HEADROOM_GATEWAY_MAX_PENDING_TURNS at a time (default 10000, oldest evicted first), and a turn may re-drive at most HEADROOM_GATEWAY_MAX_REDRIVES times (default 8).
