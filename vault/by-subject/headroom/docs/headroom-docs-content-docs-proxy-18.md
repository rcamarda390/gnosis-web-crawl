---
title: "Proxy Server: `POST /v1/compress` (cont. 13)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 13)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-17", "headroom-docs-content-docs-proxy-19"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 13).

## `POST /v1/compress` (cont. 13)

When `relay_usage` is owed, the turn's `/stats` record is deferred until the response half arrives with billed input and output, cache counts, provider status and latency; a turn that never comes back is recorded as-is when it expires. Pending turns live `HEADROOM_GATEWAY_TURN_TTL_SECONDS` (default `120`, refreshed on every `redrive`), at most `HEADROOM_GATEWAY_MAX_PENDING_TURNS` at a time (default `10000`, oldest evicted first), and a turn may re-drive at most `HEADROOM_GATEWAY_MAX_REDRIVES` times (default `8`).

**`config.mode: "ccr"` on this contract.** When markers were inserted and re-driving is allowed, Headroom injects the `headroom_retrieve` tool into `body.tools` (`ccr_tool_injected` in `transforms_applied`), adds the `redrive` obligation, and the response half answers the model's retrieval calls itself — the gateway just keeps re-driving. Without `can_redrive`, `ccr` mode behaves as it does today: the markers are yours to resolve.

#### `POST /v1/compress/response`

The response half. Same exposure rules as `/v1/compress`: loopback-only unless `HEADROOM_COMPRESS_ALLOW_REMOTE=1`, and `HEADROOM_PROXY_TOKEN` applies.

## `POST /v1/compress` (cont. 14)

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `turn_id` | string | yes | From the request half. |
| `status` | integer | no | Provider HTTP status, `100`–`599`. Default `200`. Hooks only start on a `200`. |
| `latency_ms` | number | no | Gateway-measured provider latency, added to the turn's recorded latency. Must be non-negative. |
| `round` | integer | no | Which provider call this response answers: `0` for the original forward, `n` for the `n`-th re-drive (the `round` this endpoint returned). Makes the call idempotent: a retried relay for a round already answered gets the same `redrive` answer again instead of being fed to the hook, and its usage is not billed twice. A round ahead of the turn is a `400`. |
| `usage` | object | no | The provider's usage block, in any accepted shape (below). |
| `response` | object | no | The full provider response JSON. **Required** when the turn carries `redrive` and the provider call succeeded (`2xx`). A failed call closes the turn with its `status` alone. |
| `model` | string | no | Provider-reported model. Accepted, not read today. |

Accepted `usage` shapes — the whole provider response body works too, since a nested `usage` key is descended into once:

- Anthropic: `input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`
- OpenAI chat: `prompt_tokens`, `completion_tokens`, `prompt_tokens_details.cached_tokens`
- OpenAI Responses: `input_tokens`, `output_tokens`, `input_tokens_details.cached_tokens`
- Kong's flattened `ai.proxy` log shape: `prompt_tokens`, `completion_tokens`, top-level `cached_tokens`

Booleans and negative counts are a `400`. Usage with no cache field is accepted but not applied to the session tracker; the apply rule is `/v1/usage`'s (a positive count, or both cache fields present at `0`). Across re-drive rounds the billed counters are summed and the cache fields come from the latest round that carried them.
