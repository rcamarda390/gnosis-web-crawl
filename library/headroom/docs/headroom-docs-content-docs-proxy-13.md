---
title: "Proxy Server: Antigravity IDE"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Antigravity IDE."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-12.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-14.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Antigravity IDE.

## Antigravity IDE

Google's Antigravity IDE can route its model traffic through the proxy:

```bash
headroom wrap antigravity          # Start proxy + print Antigravity setup instructions
headroom mcp install --agent antigravity   # Register the Headroom MCP server in Antigravity
```

The Antigravity IDE does not support third-party model providers — its
agent models are Google-managed, so there is no settings panel to point
at the proxy. What the proxy does offer Antigravity users:

- MCP tools: mcp install writes the Headroom server into Antigravity's
  global mcp_config.json under ~/.gemini/ (preferring the install's
  current location when one already exists) and refuses to overwrite a
  config file that does not parse as JSON.
- Native traffic: google-antigravity clients are accepted on
  POST /v1internal:streamGenerateContent
  and routed upstream like any other Cloud Code request.

The Antigravity CLI (agy), unlike the IDE, accepts a custom endpoint
via its GOOGLE_GEMINI_BASE_URL setting — the one Antigravity surface
where a custom model endpoint is supported.

## POST /v1/compress

Compression-only endpoint. Compresses messages and returns them without ever making a completion request to an LLM provider — no generation, no provider API key, no upstream chat call. Used by the TypeScript SDK, by LiteLLM's headroom guardrail, and by API gateways running Headroom as a sidecar.

It does run local ML models

"No LLM call" means no *generative* request to a provider. Compression itself is ML-backed: Kompress is a ModernBERT encoder that scores tokens for retention (classification, not generation), and Magika classifies content types. Both run in-process by default, so budget CPU and memory for the sidecar accordingly.

If HEADROOM_KOMPRESS_ENDPOINT is set, Kompress inference is offloaded over HTTP to that model server — real egress from the sidecar, which matters if you deployed it expecting none. Only inference goes remote: the CCR store and retrieval markers stay proxy-local, and original content never persists off-box. Leave the variable unset to keep everything in-process, or run with HEADROOM_DISABLE_KOMPRESS=1 for structural compression only.

Loopback-only by default

This route is restricted to loopback callers and answers everyone else with 404, not 403 — deliberately, so it stays invisible to external scanners. A gateway calling it from another host or pod therefore sees what looks like a missing route.

Both the client IP and the inbound Host: header must name loopback. In container environments (Docker/Podman), requests from the container host gateway are also admitted under loopback Host: headers, but only when HEADROOM_PROXY_TOKEN is set or HEADROOM_ALLOW_UNAUTHENTICATED_BIND=1 declares a 127.0.0.1 publication (the shipped launchers set it). The gateway address alone can't tell the host from another container on the same bridge. To allow arbitrary remote callers, set HEADROOM_COMPRESS_ALLOW_REMOTE=1. HEADROOM_PROXY_TOKEN still applies if set. The same policy applies to POST /v1/usage.
