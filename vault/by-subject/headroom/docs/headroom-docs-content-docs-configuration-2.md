---
title: "Configuration: Proxy upstream override (`x-headroom-base-url`)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Configuration: Proxy upstream override (`x-headroom-base-url`)."
relates_to: ["headroom-docs-content-docs-configuration", "headroom-docs-content-docs-configuration-3"]
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Configuration: Proxy upstream override (`x-headroom-base-url`).

## Proxy upstream override (`x-headroom-base-url`)

When using the proxy, send the `x-headroom-base-url` request header to route a
single request to a different upstream instead of the configured provider URL.
This lets a client that speaks a provider's wire format authenticate against a
compatible gateway (for example an OpenAI-compatible endpoint, or an
Anthropic-Messages gateway such as OpenCode Zen) without changing the proxy
configuration.

The header is honored by the OpenAI-compatible routes, the Anthropic Messages
route (`POST /v1/messages`), and the generic passthrough route. The proxy
forwards the request to `<x-headroom-base-url>` + the original request path
(e.g. `/v1/messages`). An empty or whitespace-only value is ignored and the
configured upstream is used.

```bash
curl http://127.0.0.1:8787/v1/messages \
  -H "content-type: application/json" \
  -H "anthropic-version: 2023-06-01" \
  -H "x-headroom-base-url: https://opencode.ai/zen/go" \
  -H "x-api-key: <gateway-api-key>" \
  -d '{"model":"glm-5.2","max_tokens":16,"messages":[{"role":"user","content":"hi"}]}'
```

When `HEADROOM_STRIP_INTERNAL_HEADERS` is `enabled` (the default), the proxy
reads this header for routing and then strips it before forwarding upstream.

#### Configured secret headers are not sent to arbitrary upstreams

`ANTHROPIC_TARGET_API_HEADERS` / `OPENAI_TARGET_API_HEADERS` hold operator
secrets. Because `x-headroom-base-url` is chosen by the *client*, those headers
are only attached when the destination is one the operator designated:

- a host in the configured provider targets (`ANTHROPIC_TARGET_API_URL`,
  `OPENAI_TARGET_API_URL`, and the Gemini/Vertex/Cloud Code equivalents), or
- a host listed in `HEADROOM_UPSTREAM_ALLOWED_HOSTS` (comma-separated).

## Proxy upstream override (`x-headroom-base-url`) (cont. 1)

A request to any other upstream is **still proxied** — it just does not carry
your configured headers, and the proxy logs
`upstream_extra_headers_withheld host=<host>` once per host. If you route to a
gateway via this header and need your configured headers to reach it, add its
host to `HEADROOM_UPSTREAM_ALLOWED_HOSTS`:

```bash
export HEADROOM_UPSTREAM_ALLOWED_HOSTS="gateway.internal,api.example-gateway.ai"
```

Matching is on the parsed hostname and is exact — no wildcards — so
`api.anthropic.com.evil.example` and `https://api.anthropic.com@evil.example`
do not match `api.anthropic.com`.

#### `x-headroom-base-url` is refused when an outbound proxy is in the way

Because the destination is chosen by the client, the proxy validates it by
resolving the hostname and rejecting non-public addresses — and then dials the
address it validated, rather than resolving the name a second time at connect
time. Without that second half, a hostname whose authoritative DNS is
attacker-controlled can answer the check with a public address and the
connection with `169.254.169.254` or an RFC1918 host (DNS rebinding).

An outbound HTTP or SOCKS proxy (`HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`) is
handed the target *by name* — in the request line, in `CONNECT`, in the SOCKS5
address — and resolves it itself, from its own network, after the check ran.
Headroom cannot enforce the validated address there, so a request carrying
`x-headroom-base-url` that would route through the proxy is **refused** rather
than forwarded on a verdict nothing enforces.

This affects only client-supplied upstreams. Every operator-configured provider
URL goes through the proxy exactly as before. If you need a specific endpoint
reachable via `x-headroom-base-url` through an outbound proxy, name it in
`HEADROOM_ALLOWED_BASE_URLS` — an explicit operator decision to admit that
destination by name, which also turns off the resolve-and-pin check for it.
