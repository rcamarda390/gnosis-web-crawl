---
title: "Proxy Server: `POST /v1/compress` (cont. 7)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 7)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-14", "headroom-docs-content-docs-proxy-16"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 7).

## `POST /v1/compress` (cont. 7)

- **Forward the returned messages verbatim.** They are what the next turn replays.
- **`compress_user_messages` is refused** (`400`). User-message rewrites are not byte-replayable across turns, so they would bust the prefix later.
- **Timeouts and busy sessions are a `503`, never fail-open.** Handing back originals would leave the caller forwarding bytes the replay state does not know about, so a compression timeout answers `503` with `error.type = "compression_timeout"`; retry the turn and it lands on consistent state. Turns for one session are serialized under a per-session lock, and a concurrent turn for the same session that waits more than 10 seconds gets the same `503`.
- **State is in-process.** The replay cache lives for `HEADROOM_COMPRESSION_CACHE_TTL_SECONDS` of idle time (3900 by default, floor 600); the tracker's usage state expires after 10 idle minutes. Multi-process deployments (gunicorn workers, replicas) must pin a session to one process — hash the upstream on the session id — or replay silently misses.
- `HEADROOM_COMPRESS_SESSION_FROM_HEADER=1` lets the `x-headroom-session-id` header stand in for `config.session_id`. Off by default: gateways commonly stamp that header on all traffic, and a value shared across conversations (Claude Code subagents do this) would blend them into one replay state.

**Relaying provider usage: `POST /v1/usage`.** Session mode never sees the provider's response, so cache-hit attribution and savings accounting for the session come from this optional relay (same exposure rules as `/v1/compress`). Post the provider's `usage` block under the session id:

```json
{
  "session_id": "conv-8f1c",
  "usage": { "cache_read_input_tokens": 11800, "cache_creation_input_tokens": 400 }
}
```

## `POST /v1/compress` (cont. 8)

OpenAI-shaped usage is accepted too: `prompt_tokens_details.cached_tokens` or a flat `cached_tokens` is read as the cache-read count (OpenAI reports no write counter). A block carrying none of these fields is a `400` — it has no cache signal, and reading it as zeros would wipe the tracker's cached-prefix state.

The reply is `{ "session_id": "conv-8f1c", "frozen_message_count": 12, "applied": true }`. `applied: false` with `reason: "no_cache_signal"` means the only present field was `0` (a fully cold turn can only be asserted with both fields present). `404` with `error.type = "unknown_session"` means the tracker's state for that session has expired — replay may still be active; only this telemetry landed nowhere. `503` with `error.type = "session_busy"` means a compress turn for the session is in flight; retry.

The relay is telemetry only. It never raises the frozen count, because a provider-confirmed count could freeze a message whose cache entry has since been evicted. Skipping it costs attribution, never correctness.

#### Gateway mode (two-half turn contract)

An API gateway that owns routing (Kong, LiteLLM, a custom sidecar) never lets Headroom see the provider's response, which rules out every transform whose reload step needs it. Gateway mode splits one model turn into two HTTP calls: the **request half** (`POST /v1/compress` with a top-level `gateway` object) returns the complete provider body plus the *obligations* the gateway must redeem, and the **response half** (`POST /v1/compress/response`) takes the provider's answer and either finishes the turn or asks the gateway to call the provider again.

The rule behind it is the proxy's own **no shrink without reload**, moved to the API boundary: a transform whose reload step needs the response only runs when the gateway has said it can re-drive. A body without a `gateway` key never touches any of this — stateless and session behaviour are unchanged.
