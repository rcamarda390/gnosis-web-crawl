---
title: "Headroom Metrics — Dashboard Guide: Cache panel"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Headroom Metrics — Dashboard Guide: Cache panel."
relates_to:
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-3.md
---

# Headroom Metrics — Dashboard Guide

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Headroom Metrics — Dashboard Guide: Cache panel.

## Cache panel

| Metric | What it shows |
|---|---|
| headroom_provider_cache_hit_requests_total{provider} | Requests that read from the provider's prompt cache. |
| headroom_provider_cache_requests_total{provider} | Requests with any cache activity. The correct denominator for hit rate. |
| headroom_cache_read_tokens_total{provider} | Tokens served from cache (the discounted ones). |
| headroom_cache_write_tokens_total{provider} | Tokens written into cache (these carry a premium). |
| headroom_cache_write_ttl_tokens_total{provider,ttl} | Cache writes split by TTL — 5m vs 1h. |
| headroom_uncached_input_tokens_total{provider} | Input tokens that missed cache entirely. |
| headroom_cache_bust_total | Requests where compression broke a cached prefix. Should stay near zero. |
| headroom_cache_miss_attribution_total{provider,reason} | Why a cached prefix missed — ttl_expiry, prefix_change, unknown. |

```promql
# Cache hit rate by provider
sum by (provider) (rate(headroom_provider_cache_hit_requests_total[5m]))
  / sum by (provider) (rate(headroom_provider_cache_requests_total[5m]))

# Compression breaking cache — alert if this rises
rate(headroom_cache_bust_total[5m])
```

> Don't use headroom_requests_cached_total as a hit rate. It mixes the provider's prompt cache with Headroom's own response cache into one boolean, so it measures neither.

## Traffic & health panel

| Metric | What it shows |
|---|---|
| headroom_requests_total | Completed requests — the denominator for success-side stats, not total traffic. A request that ended in a 4xx, 5xx or 429 never reaches it. Unlabelled. |
| headroom_inbound_requests_total | Every inbound HTTP request the proxy accepted, whatever the outcome. This is the all-traffic counter. |
| headroom_requests_by_provider{provider} | Traffic split by provider — anthropic, openai, gemini, bedrock… Completed requests only, same denominator as headroom_requests_total. Use headroom_requests_failed_total{provider} for the failure side. |
| headroom_requests_by_model{model} | Traffic split by model. Capped at 1024 distinct; overflow lands in model="other", as do names with control characters or over 128 chars. Completed requests only. |
| headroom_requests_failed_total{provider} | Requests that failed upstream — 4xx and 5xx, excluding 429. Excluded from headroom_requests_total, so add it back when you compute a rate. |
| headroom_requests_rate_limited_total{source} | Requests rejected with 429, by either Headroom's own rate limiter (source="headroom") or the upstream provider (source="upstream"). Excluded from headroom_requests_total. |
| headroom_compression_failed_total{reason} | Compression failures — timeout or error. Fails open, so traffic keeps flowing but savings quietly stop. Worth an alert. |
| headroom_compression_quarantine_total{event} | Compression disabled after repeated timeouts — activated, skipped, released. |
| headroom_inbound_requests_active | In-flight requests, gauge. Counts all HTTP including /metrics. |
| headroom_active_ws_sessions | Live Codex WebSocket sessions, gauge. |
