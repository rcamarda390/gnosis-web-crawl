---
title: "Proxy Server: Codex Live voice WebSocket"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: Codex Live voice WebSocket."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-10", "headroom-docs-content-docs-proxy-12"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: Codex Live voice WebSocket.

## Codex Live voice WebSocket

The proxy relays Codex Live voice frames without parsing or transforming them.
These paths use the same transparent transport:

- `ws://localhost:8787/v1/live`
- `ws://localhost:8787/v1/codex/live`
- `ws://localhost:8787/backend-api/live`
- `ws://localhost:8787/backend-api/codex/live`

Subscription authentication uses the derived ChatGPT backend path. API-key
authentication preserves the selected OpenAI-compatible base URL and inbound
path. The backend Live suffix defaults to `/live` and can be corrected with
`HEADROOM_CODEX_LIVE_WS_PATH` if the upstream contract changes. The exact
ChatGPT backend path is not confirmed by this proxy documentation.

## `POST /v1internal:streamGenerateContent`

Google Cloud Code Assist / Antigravity compatibility endpoint used by Pi-style `google-gemini-cli` and `google-antigravity` providers.

The proxy also accepts:
- `POST /v1/v1internal:streamGenerateContent`

## `POST /v1/compress`

Compression-only endpoint. Compresses messages and returns them without ever making a **completion request to an LLM provider** — no generation, no provider API key, no upstream chat call. Used by the TypeScript SDK, by LiteLLM's `headroom` guardrail, and by API gateways running Headroom as a sidecar.

<Callout type="info" title="It does run local ML models">
"No LLM call" means no *generative* request to a provider. Compression itself is ML-backed: **Kompress** is a ModernBERT encoder that scores tokens for retention (classification, not generation), and Magika classifies content types. Both run in-process by default, so budget CPU and memory for the sidecar accordingly.

If `HEADROOM_KOMPRESS_ENDPOINT` is set, Kompress inference is offloaded over HTTP to that model server — **real egress from the sidecar**, which matters if you deployed it expecting none. Only inference goes remote: the CCR store and retrieval markers stay proxy-local, and original content never persists off-box. Leave the variable unset to keep everything in-process, or run with `HEADROOM_DISABLE_KOMPRESS=1` for structural compression only.
</Callout>

<Callout type="warning" title="Loopback-only by default">
This route is restricted to loopback callers and answers everyone else with **`404`**, not `403` — deliberately, so it stays invisible to external scanners. A gateway calling it from another host or pod therefore sees what looks like a missing route.

Both the client IP and the inbound `Host:` header must name loopback. In container environments (Docker/Podman), requests forwarded from the container host gateway are also admitted under loopback `Host:` headers. To allow arbitrary remote callers, set `HEADROOM_COMPRESS_ALLOW_REMOTE=1`. `HEADROOM_PROXY_TOKEN` still applies if set. The same policy applies to [`POST /v1/usage`](#relaying-provider-usage-post-v1usage).
</Callout>

#### Message format
