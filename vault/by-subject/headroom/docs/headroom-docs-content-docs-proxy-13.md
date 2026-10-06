---
title: "Proxy Server: `POST /v1/compress` (cont. 3)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 3)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-12", "headroom-docs-content-docs-proxy-14"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 3).

## `POST /v1/compress` (cont. 3)

- **unset (default)** — marker-free. Emits no `<<ccr:…>>` retrieval markers and writes nothing to the CCR store, so you can forward the returned messages straight to a provider. This is the right mode for a gateway or guardrail that just swaps `messages` and forwards.
- **`ccr`** — emits CCR markers and writes to the store. Only for callers that also inject the `headroom_retrieve` tool *and* can reach `/v1/retrieve` (itself loopback-only). Markers are a dangling pointer for the model otherwise.
- **`lossy_inline`** (alias `lossless_then_lossy`) — runs the lossless byte/data fold first, then compresses the folded remainder. Marker-free.

#### Response

| Field | Type | Description |
| --- | --- | --- |
| `messages` | array | Compressed messages, in the shape you sent. |
| `tokens_before` | integer | Token count before compression. |
| `tokens_after` | integer | Token count after compression. |
| `tokens_saved` | integer | `tokens_before - tokens_after`. |
| `compression_ratio` | number | `tokens_after / tokens_before` — so **lower is better**. A ratio of `0.23` means a 77% reduction, not 23%. `1.0` when nothing was compressed. |
| `transforms_applied` | array | Transform labels that ran. |
| `transforms_summary` | object | Per-transform counts. |
| `ccr_hashes` | array | Retrieval hashes for markers inserted (empty unless `mode: "ccr"`). |
| `session` | object | [Session mode](#session-mode) only: `{ "id", "frozen_message_count", "cached_prefix_replayed" }`. |

```json
{
  "messages": [{ "role": "user", "content": "..." }],
  "tokens_before": 15000,
  "tokens_after": 3500,
  "tokens_saved": 11500,
  "compression_ratio": 0.23,
  "transforms_applied": ["router:smart_crusher:0.35"],
  "transforms_summary": { "router:smart_crusher:0.35": 1 },
  "ccr_hashes": []
}
```

#### Headers

`x-headroom-bypass: true` (case-insensitive) skips compression entirely and echoes your messages back with zeroed metrics. The bypass and empty-messages responses omit `transforms_summary`.

## `POST /v1/compress` (cont. 4)

#### Errors and fail-open

| Status | Body | When |
| --- | --- | --- |
| `400` | `error.type = "invalid_request"` | Missing `messages` or `model`, malformed JSON, invalid `config.mode`, `config.frozen_message_count` or `config.session_id`, `session_id` combined with `compress_user_messages`, or a malformed `gateway` block. |
| `401` | — | `HEADROOM_PROXY_TOKEN` is set and the bearer token is missing or wrong. |
| `404` | — | Non-loopback caller without `HEADROOM_COMPRESS_ALLOW_REMOTE=1`. |
| `503` | `error.type = "compression_error"` | Compression failed unexpectedly. |
| `503` | `error.type = "compression_timeout"` | Session mode only: the turn timed out or the session's lock was busy. Retry the turn. |

Without a session, compression **fails open on timeout**: you get `200` with your original messages, zeroed metrics, plus `compression_skipped: true` and `skip_reason: "compression_timeout"`. Always check `compression_skipped` if you need to know whether compression actually ran. In session mode the same timeout is a `503` instead — see below for why.

Requests are recorded under `provider="compress"` in `/stats` and `/metrics`.

#### Multi-turn usage: keeping the prefix cache

This is the single most important thing to get right, and the default is not safe for an agent loop.

When Headroom proxies a request itself it watches the provider's cache hit rate turn over turn and freezes the already-cached prefix. Without `config.session_id`, `/v1/compress` cannot do that: it sees one isolated call and has no idea what the provider already cached. You have two options — let Headroom keep the state ([session mode](#session-mode), below) or keep it yourself with `frozen_message_count`, which the rest of this section covers.
