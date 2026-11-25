---
title: "Proxy Server: POST /v1/compress (cont. 8)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 8)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-16.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-18.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 8).

## POST /v1/compress (cont. 8)

| Field | Type | Description |
| --- | --- | --- |
| id | string | The session id this turn ran under: config.session_id as sent, or the x-headroom-session-id header when HEADROOM_COMPRESS_SESSION_FROM_HEADER=1 and config.session_id is absent. |
| frozen_message_count | integer | How many leading messages the pipeline was told not to recompress this turn. Headroom counts the leading run it can replay from the session's compression cache: plain messages always count, a tool result counts only once its content is in that cache, and the last message never counts. An explicit config.frozen_message_count wins when larger. It is derived from Headroom's own state, not from the provider, and it can be non-zero on a first turn. |
| cached_prefix_replayed | boolean | true when the pipeline's output for some leading messages differed from what this endpoint returned for the session last turn, and Headroom overwrote those messages with last turn's bytes. false when nothing was overwritten: when the serving process holds no previous turn for the session (a first turn, expired state, or a replica that never served or loaded it), when the pipeline already produced last turn's bytes (the usual case), or when the replay was skipped as unsafe (this turn's messages do not line up with last turn's, or the replay would be larger than the pipeline's output). So false does not mean the returned prefix matches last turn's. |

cached_prefix_replayed is not a prompt-cache hit

cached_prefix_replayed reports Headroom's own repair step. It says nothing about whether the provider served the prefix from its prompt cache. false is the normal value on a healthy session, and it is also what a turn that changed the prefix returns when there was nothing to replay. Read cache hits and misses from the provider's usage (cache_read_input_tokens, prompt_tokens_details.cached_tokens).

What differs from the stateless contract:

## POST /v1/compress (cont. 9)

- Forward the returned messages verbatim. They are what the next turn replays.
- compress_user_messages is refused (400). User-message rewrites are not byte-replayable across turns, so they would bust the prefix later.
- Timeouts and busy sessions are a 503, never fail-open. Handing back originals would leave the caller forwarding bytes the replay state does not know about, so a compression timeout answers 503 with error.type = "compression_timeout"; retry the turn and it lands on consistent state. Turns for one session are serialized under a per-session lock, and a concurrent turn for the same session that waits more than 10 seconds gets the same 503.
- State is in-process by default. The replay cache lives for HEADROOM_COMPRESSION_CACHE_TTL_SECONDS of idle time (3900 by default, floor 600); the tracker's usage state expires after 10 idle minutes. Without a shared store, multi-process deployments (gunicorn workers, replicas) must pin a session to one process — hash the upstream on the session id — or replay silently misses.
- HEADROOM_COMPRESS_SESSION_STORE=redis://... shares sessions across replicas. Every replica also keeps each session's tracker in Redis, so any replica can serve the session's next turn and its POST /v1/usage. It needs the redis extra, which every Docker image includes. It also selects the Redis CCR store unless HEADROOM_CCR_BACKEND names another, so CCR markers resolve on any replica. Two limits remain. The per-session lock is per process: two concurrent turns of one session on two replicas both run, the first write wins (compare-and-set), and the next turn continues from the winner. Gateway-mode pending turns stay in-process, so POST /v1/compress/response must reach the replica that answered the request half; re-drive therefore still needs real affinity (gateway.session_affinity).
