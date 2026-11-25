---
title: "Proxy Server: GET /health"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: GET /health."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-11.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-13.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: GET /health.

## GET /health

```bash
curl http://localhost:8787/health
```

```json
{
  "status": "healthy",
  "optimize": true,
  "stats": {
    "total_requests": 42,
    "tokens_saved": 15000,
    "savings_percent": 45.2
  }
}
```

## GET /stats

Live session statistics plus durable persistent_savings totals. Stored at ~/.headroom/proxy_savings.json (override with HEADROOM_SAVINGS_PATH).

```bash
curl http://localhost:8787/stats
```

## GET /stats-history

Durable history with hourly, daily, weekly, and monthly rollups. Powers the /dashboard view.

```bash
curl http://localhost:8787/stats-history
curl "http://localhost:8787/stats-history?format=csv&series=weekly"
```

## GET /metrics

Prometheus-format metrics for monitoring.

```bash
curl http://localhost:8787/metrics
```

```
headroom_requests_total{mode="optimize"} 1234
headroom_tokens_saved_total 5678900
headroom_persistent_savings_tokens_saved_total 5678900
headroom_compression_ratio_bucket{le="0.5"} 890
headroom_latency_seconds_bucket{le="0.01"} 800
headroom_cache_hits_total 456
```

headroom_tokens_saved_total is the runtime counter for the current proxy process. Use headroom_persistent_savings_tokens_saved_total for durable lifetime savings that match /stats.persistent_savings.

## POST /v1/messages

Anthropic API format. The proxy compresses messages, forwards to Anthropic, and returns the response.

## POST /v1/chat/completions

OpenAI API format. The proxy compresses messages, forwards to OpenAI, and returns the response.

On translated backends (anyllm, litellm-<provider>), streaming token accounting uses the latest provider usage snapshot. Providers may repeat a cumulative usage block on several content chunks before the terminal frame; the final counts win. A frame that omits a field leaves the earlier value alone, while an explicitly reported zero replaces it — so /stats and the cache-hit-rate metrics report what the provider last said, not the first nonzero count it sent.

## POST /v1/responses

OpenAI Responses API format. The proxy compresses input payloads where applicable, forwards the request, and returns the response.

For Codex-compatible clients, the proxy also accepts these alias paths and routes them through the same handler:
- POST /v1/codex/responses
- POST /backend-api/responses
- POST /backend-api/codex/responses

Matching WebSocket and subpath aliases are also supported for Codex flows.

## Codex Live voice WebSocket

The proxy relays Codex Live voice frames without parsing or transforming them.
These paths use the same transparent transport:

- ws://localhost:8787/v1/live
- ws://localhost:8787/v1/codex/live
- ws://localhost:8787/backend-api/live
- ws://localhost:8787/backend-api/codex/live

Subscription authentication uses the derived ChatGPT backend path. API-key
authentication preserves the selected OpenAI-compatible base URL and inbound
path. The backend Live suffix defaults to /live and can be corrected with
HEADROOM_CODEX_LIVE_WS_PATH if the upstream contract changes. The exact
ChatGPT backend path is not confirmed by this proxy documentation.

## POST /v1internal:streamGenerateContent

Google Cloud Code Assist / Antigravity compatibility endpoint used by Pi-style google-gemini-cli and google-antigravity providers.

The proxy also accepts:
- POST /v1/v1internal:streamGenerateContent
