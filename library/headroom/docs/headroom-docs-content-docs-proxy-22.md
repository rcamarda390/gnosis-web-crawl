---
title: "Proxy Server: POST /v1/compress (cont. 19)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 19)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-21.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-23.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 19).

## POST /v1/compress (cont. 19)

config.mode: "ccr" on this contract. When markers were inserted and re-driving is allowed, Headroom injects the headroom_retrieve tool into body.tools (ccr_tool_injected in transforms_applied), adds the redrive obligation, and the response half answers the model's retrieval calls itself — the gateway just keeps re-driving. Without can_redrive, ccr mode behaves as it does today: the markers are yours to resolve. Gemini and Converse bodies cannot use ccr mode (see above).

#### POST /v1/compress/response

The response half. Same exposure rules as /v1/compress: loopback-only unless HEADROOM_COMPRESS_ALLOW_REMOTE=1, and HEADROOM_PROXY_TOKEN applies.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| turn_id | string | yes | From the request half. |
| status | integer | no | Provider HTTP status, 100–599. Default 200. Hooks only start on a 200. |
| latency_ms | number | no | Gateway-measured provider latency, added to the turn's recorded latency. Must be non-negative. |
| round | integer | no | Which provider call this response answers: 0 for the original forward, n for the n-th re-drive (the round this endpoint returned). Makes the call idempotent: a retried relay for a round already answered gets the same redrive answer again instead of being fed to the hook, and its usage is not billed twice. A round ahead of the turn is a 400. |
| usage | object | no | The provider's usage block, in any accepted shape (below). |
| response | object | no | The full provider response JSON. Required when the turn carries redrive and the provider call succeeded (2xx). A failed call closes the turn with its status alone. |
| model | string | no | Provider-reported model. Accepted, not read today. |

Accepted usage shapes — the whole provider response body works too, since a nested usage key is descended into once:

## POST /v1/compress (cont. 20)

- Anthropic: input_tokens, output_tokens, cache_read_input_tokens, cache_creation_input_tokens
- OpenAI chat: prompt_tokens, completion_tokens, prompt_tokens_details.cached_tokens
- OpenAI Responses: input_tokens, output_tokens, input_tokens_details.cached_tokens
- Kong's flattened ai.proxy log shape: prompt_tokens, completion_tokens, top-level cached_tokens

Booleans and negative counts are a 400. Usage with no cache field is accepted but not applied to the session tracker; the apply rule is /v1/usage's (a positive count, or both cache fields present at 0). Across re-drive rounds the billed counters are summed and the cache fields come from the latest round that carried them.

There are two answers. done ends the turn:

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

response is what to send to the client. On a turn with no re-drive it is the hook's replacement when there is one, otherwise null and you forward the provider response you already hold. After one or more re-drives it is never null: it is the hook's replacement or the latest provider response, with usage set to the whole turn's bill. frozen_message_count is the session's count after the usage was applied (null for a stateless turn). usage_applied is false when the usage carried no cache signal, the session had expired, or its lock was busy — never an error, since the turn is finishing and there is nothing to retry with. billed_usage is what the provider billed for the whole turn: every counter, cache reads and writes included, summed across all rounds, in Anthropic keys (null when no usage was relayed). That total is the re-driven response's usage, since the client made one call. After done the turn is gone.

redrive asks for another provider call:
