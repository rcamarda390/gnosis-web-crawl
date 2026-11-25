---
title: "Proxy Server: POST /v1/compress (cont. 10)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 10)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-17.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-19.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 10).

## POST /v1/compress (cont. 10)

- An unreachable Redis does not fail turns. A Redis error is a miss: the replica serves from its own memory, logs one WARNING when a kind of call (read, write) starts failing and an INFO when it works again, and skips Redis for 5 seconds after a connection error (each command times out after 1 second). The cost is the sharing. A replica with no local state for the session recompresses the history, which is slower, and the prefix it returns can differ from last turn's, which is a provider prompt-cache miss. cached_prefix_replayed stays false on those turns. A Redis that comes back empty is refilled as each session's next turn writes it whole. Run Redis with high availability if prompt-cache hits matter.
- HEADROOM_COMPRESS_SESSION_FROM_HEADER=1 lets the x-headroom-session-id header stand in for config.session_id. Off by default: gateways commonly stamp that header on all traffic, and a value shared across conversations (Claude Code subagents do this) would blend them into one replay state.

Relaying provider usage: POST /v1/usage. Session mode never sees the provider's response, so cache-hit attribution and savings accounting for the session come from this optional relay (same exposure rules as /v1/compress). Post the provider's usage block under the session id:

```json
{
  "session_id": "conv-8f1c",
  "usage": { "cache_read_input_tokens": 11800, "cache_creation_input_tokens": 400 }
}
```

OpenAI-shaped usage is accepted too: prompt_tokens_details.cached_tokens or a flat cached_tokens is read as the cache-read count (OpenAI reports no write counter). A block carrying none of these fields is a 400 — it has no cache signal, and reading it as zeros would wipe the tracker's cached-prefix state.

## POST /v1/compress (cont. 11)

The reply is { "session_id": "conv-8f1c", "frozen_message_count": 12, "applied": true }. applied: false with reason: "no_cache_signal" means the only present field was 0 (a fully cold turn can only be asserted with both fields present). 404 with error.type = "unknown_session" means the tracker's state for that session has expired — replay may still be active; only this telemetry landed nowhere. 503 with error.type = "session_busy" means a compress turn for the session is in flight; retry.

The relay is telemetry only. It never raises the frozen count, because a provider-confirmed count could freeze a message whose cache entry has since been evicted. Skipping it costs attribution, never correctness.

#### Gateway mode (two-half turn contract)

An API gateway that owns routing (Kong, LiteLLM, a custom sidecar) never lets Headroom see the provider's response, which rules out every transform whose reload step needs it. Gateway mode splits one model turn into two HTTP calls: the request half (POST /v1/compress with a top-level gateway object) returns the complete provider body plus the *obligations* the gateway must redeem, and the response half (POST /v1/compress/response) takes the provider's answer and either finishes the turn or asks the gateway to call the provider again.

The rule behind it is the proxy's own no shrink without reload, moved to the API boundary: a transform whose reload step needs the response only runs when the gateway has said it can re-drive. A body without a gateway key never touches any of this — stateless and session behaviour are unchanged.

The gateway block. Presence is the switch: "gateway": {} is gateway mode with every default. Unknown keys are ignored (a newer plugin can talk to an older Headroom); a non-object block or a non-boolean field is a 400.
