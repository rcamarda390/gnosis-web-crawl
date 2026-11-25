---
title: "Proxy Server: POST /v1/compress (cont. 21)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 21)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-22.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-24.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 21).

## POST /v1/compress (cont. 21)

```json
{
  "action": "redrive",
  "turn_id": "3d2f6c0e0b0a4e1a9c1b2f3d4e5f6a7b",
  "request": { "model": "gpt-4o", "messages": [], "tools": [] },
  "round": 1
}
```

Send request to the provider exactly as given — it is the provider body with the hook's messages and possibly reloaded tools — and post the provider's JSON back under the same turn_id. Past HEADROOM_GATEWAY_MAX_REDRIVES the turn ends with done and the latest provider response. Hook failures never fail the turn either: the answer is done, with the latest provider response after a re-drive, or response: null before one, and the gateway forwards what it gets.

| Status | Body | When |
| --- | --- | --- |
| 400 | error.type = "invalid_request" | Malformed JSON, missing or invalid turn_id, status not an HTTP status code, negative latency_ms, non-object usage or response, boolean or negative usage counts. |
| 400 | error.type = "missing_response" | The turn carries redrive and response is absent. |
| 404 | error.type = "unknown_turn" | Never registered (the request half returned no obligations), already finished, or expired. |
| 409 | error.type = "turn_busy" | A response-half call for this turn is already being driven. |
| 400 | error.type = "round_out_of_sequence" | round is ahead of the round the turn is waiting for. |
| 409 | error.type = "round_already_answered" | round names a round that was already answered with done. |

#### Kong plugin

## POST /v1/compress (cont. 22)

[kong-plugin-headroom](https://github.com/headroomlabs-ai/kong-plugin-headroom) is a Kong Gateway 3.9 plugin, in its own repository and installable with luarocks install kong-plugin-headroom or as a Konnect custom plugin, that implements both halves: it sends every chat request through /v1/compress with config.session_id and a gateway block, swaps body in, relays usage from the log phase, and runs the re-drive loop in access when a redrive obligation comes back. Install steps, configuration and limits are in its README. Headroom's docker end-to-end test (tests/gateway/test_kong_integration.py, HEADROOM_KONG_E2E=1) expects a checkout of it next to this repository or at HEADROOM_KONG_PLUGIN_DIR.

The contract is itself an extension. Core exposes a compress-turn seam (headroom.proxy.compress_turn): an extension registers a contract with register_compress_turn_extension, and per request it may claim the body (begin), prepare executor-side work (prepare), rewrite the outbound messages at the one safe moment in session mode (transform, after the prefix replay and before the tracker records what was returned), add response fields and transform labels (finish), take ownership of the outcome (commit), and answer the fail-open cases (fail_open_fields). The gateway turn contract described above is installed through that seam by headroom.proxy.gateway_extension (on by default; HEADROOM_GATEWAY_CONTRACT=0 leaves it out, after which a gateway block is ignored and the endpoint answers in legacy shape). A third-party contract's install(app, config) finds the /v1/compress exposure policy on app.state.compress_route_dependencies for any route it adds.

Not the same as HEADROOM_KOMPRESS_ENDPOINT

HEADROOM_KOMPRESS_ENDPOINT points *outbound* at a remote Kompress ML model server that happens to expose a /compress path. It is unrelated to this inbound endpoint.
