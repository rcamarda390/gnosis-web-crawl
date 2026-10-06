---
title: "Proxy Server: `POST /v1/compress` (cont. 11)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 11)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-16", "headroom-docs-content-docs-proxy-18"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 11).

## `POST /v1/compress` (cont. 11)

Both fail open: any error leaves the body as built and `headers` empty.

Turn hooks registered by proxy extensions run here as they do on the proxy path. Request hooks run stream-safe-only unless `can_redrive` and `session_affinity` are both `true` — a hook that must see the response is skipped when the gateway cannot come back with one. Hook savings show up as `turn_hook` and `turn_hook:tools:<n>tok`. In session mode hooks run after the replay overlay and before the snapshot, so a hook that is not a pure function of its input busts the prefix exactly as it would on the proxy.

The response keeps every field above and adds six:

```json
{
  "messages": [{ "role": "user", "content": "..." }],
  "tokens_before": 15000,
  "tokens_after": 3500,
  "body": {
    "model": "gpt-4o",
    "messages": [{ "role": "user", "content": "..." }],
    "tools": [{ "type": "function", "function": { "name": "search", "parameters": {} } }],
    "temperature": 0.2
  },
  "turn_id": "3d2f6c0e0b0a4e1a9c1b2f3d4e5f6a7b",
  "route": { "model": "gpt-4o", "provider": "openai", "service_tier": null, "reason": "" },
  "obligations": ["relay_usage"],
  "gateway": { "can_redrive": false, "can_relay_response": true, "session_affinity": true },
  "headers": {}
}
```

## `POST /v1/compress` (cont. 12)

| Field | Description |
| --- | --- |
| `body` | The complete provider request: every pass-through field, final `messages` (the same list as top-level `messages`) and final `tools`. Never contains `config`, `gateway` or `token_budget`. Forward it as-is. |
| `headers` | Request headers the gateway must **set** on the provider request (name → value), on the original forward and on every `redrive`. `{}` when nothing is needed. Produced by turn hooks through `TurnContext.provider_headers`: only allow-listed names are honoured (today `anthropic-beta`), and `anthropic-beta` is merged behind the client's value from `gateway.request_headers` (deduplicated, client tokens first — the same merge the proxy path uses for every Headroom-required beta). The tool-search extension's native tier uses it for `advanced-tool-use-2025-11-20`. Fail-open answers always carry `{}`. |
| `turn_id` | Handle for the response half. Always present, but a turn is only *registered* — and worth posting back — when `obligations` is non-empty. |
| `route` | Advisory. `provider` is inferred from the model name (`anthropic` for names containing `claude` or `anthropic`, else `openai`) unless a routing extension published advice; when it did, its model is also written into `body.model`, so `route.model` and `body.model` never disagree. `service_tier` echoes the request. Headroom never switches the upstream itself. |
| `obligations` | `redrive` — a transform ran whose reload step needs the response; post `response` to `/v1/compress/response` and honour `redrive` answers. `relay_usage` — you offered `can_relay_response`; post status and usage when the provider answers. |
| `gateway` | Echo of the capabilities Headroom honoured. |

Fail-open answers (bypass header, empty `messages`, stateless timeout) carry the same six keys with your original body, `obligations: []` and `headers: {}`.
