---
title: "Proxy Server: `POST /v1/compress` (cont. 15)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 15)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-18", "headroom-docs-content-docs-proxy-20"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 15).

## `POST /v1/compress` (cont. 15)

There are two answers. `done` ends the turn:

```json
{
  "action": "done",
  "turn_id": "3d2f6c0e0b0a4e1a9c1b2f3d4e5f6a7b",
  "response": null,
  "frozen_message_count": 12,
  "usage_applied": true,
  "rounds": 0,
  "billed_usage": { "input_tokens": 3120, "output_tokens": 212, "cache_read_input_tokens": 20414 }
}
```

`response` is what to send to the client. On a turn with no re-drive it is the hook's replacement when there is one, otherwise `null` and you forward the provider response you already hold. After one or more re-drives it is never `null`: it is the hook's replacement or the latest provider response, with `usage` set to the whole turn's bill. `frozen_message_count` is the session's count after the usage was applied (`null` for a stateless turn). `usage_applied` is `false` when the usage carried no cache signal, the session had expired, or its lock was busy — never an error, since the turn is finishing and there is nothing to retry with. `billed_usage` is what the provider billed for the whole turn: every counter, cache reads and writes included, summed across all rounds, in Anthropic keys (`null` when no usage was relayed). That total is the re-driven `response`'s `usage`, since the client made one call. After `done` the turn is gone.

`redrive` asks for another provider call:

```json
{
  "action": "redrive",
  "turn_id": "3d2f6c0e0b0a4e1a9c1b2f3d4e5f6a7b",
  "request": { "model": "gpt-4o", "messages": [], "tools": [] },
  "round": 1
}
```

Send `request` to the provider exactly as given — it is the provider body with the hook's messages and possibly reloaded tools — and post the provider's JSON back under the same `turn_id`. Past `HEADROOM_GATEWAY_MAX_REDRIVES` the turn ends with `done` and the latest provider response. Hook failures never fail the turn either: the answer is `done`, with the latest provider response after a re-drive, or `response: null` before one, and the gateway forwards what it gets.

## `POST /v1/compress` (cont. 16)

| Status | Body | When |
| --- | --- | --- |
| `400` | `error.type = "invalid_request"` | Malformed JSON, missing or invalid `turn_id`, `status` not an HTTP status code, negative `latency_ms`, non-object `usage` or `response`, boolean or negative usage counts. |
| `400` | `error.type = "missing_response"` | The turn carries `redrive` and `response` is absent. |
| `404` | `error.type = "unknown_turn"` | Never registered (the request half returned no obligations), already finished, or expired. |
| `409` | `error.type = "turn_busy"` | A response-half call for this turn is already being driven. |
| `400` | `error.type = "round_out_of_sequence"` | `round` is ahead of the round the turn is waiting for. |
| `409` | `error.type = "round_already_answered"` | `round` names a round that was already answered with `done`. |

#### Kong plugin

[kong-plugin-headroom](https://github.com/headroomlabs-ai/kong-plugin-headroom) is a Kong Gateway 3.9 plugin, in its own repository and installable with `luarocks install kong-plugin-headroom` or as a Konnect custom plugin, that implements both halves: it sends every chat request through `/v1/compress` with `config.session_id` and a `gateway` block, swaps `body` in, relays usage from the `log` phase, and runs the re-drive loop in `access` when a `redrive` obligation comes back. Install steps, configuration and limits are in its README. Headroom's docker end-to-end test (`tests/gateway/test_kong_integration.py`, `HEADROOM_KONG_E2E=1`) expects a checkout of it next to this repository or at `HEADROOM_KONG_PLUGIN_DIR`.
