---
title: "Metrics & Monitoring"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Metrics & Monitoring."
relates_to: ["headroom-docs-content-docs-metrics-2"]
---

# Metrics & Monitoring

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Metrics & Monitoring.

Headroom provides comprehensive metrics for monitoring compression performance, cost savings, and system health through both the proxy server and the SDK.

## Stats Endpoint

```bash
curl http://localhost:8787/stats
```

```json
{
  "persistent_savings": {
    "lifetime": {
      "tokens_saved": 12500,
      "compression_savings_usd": 0.04
    }
  },
  "requests": {
    "total": 42,
    "cached": 5,
    "rate_limited": 0,
    "rate_limited_by_source": { "headroom": 0, "upstream": 0 },
    "failed": 0,
    "failed_by_provider": {}
  },
  "tokens": {
    "input": 50000,
    "output": 8000,
    "saved": 12500,
    "savings_percent": 25.0
  },
  "cost": {
    "total_cost_usd": 0.15,
    "total_savings_usd": 0.04
  },
  "cache": {
    "entries": 10,
    "total_hits": 5
  }
}
```

`requests.total` is the **completed**-request count, not total traffic: a request that
ended in a 4xx, 5xx or 429 is counted under `requests.failed` or `requests.rate_limited`
instead and never reaches `total`. `rate_limited_by_source` splits 429s into
`headroom` (Headroom's own rate limiter refused the request) and `upstream` (the provider
refused it) — different problems, different fixes. `failed_by_provider` attributes failures
to the upstream that produced them. The unlabelled `rate_limited` / `failed` totals are
unchanged.

Persistent savings are stored at `~/.headroom/proxy_savings.json` and survive proxy restarts. Override the path with `HEADROOM_SAVINGS_PATH`.

## Historical Savings

```bash
curl http://localhost:8787/stats-history
```

Returns durable compression history with hourly, daily, weekly, and monthly rollups. Supports CSV export:

```bash
curl "http://localhost:8787/stats-history?format=csv&series=daily"
curl "http://localhost:8787/stats-history?format=csv&series=monthly"
```

## Prometheus Metrics

```bash
curl http://localhost:8787/metrics
```

```
# HELP headroom_requests_total Total requests processed
headroom_requests_total 1234

# HELP headroom_tokens_saved_total Total tokens saved
headroom_tokens_saved_total 5678900

# HELP headroom_persistent_savings_tokens_saved_total Durable lifetime input tokens saved by proxy compression
headroom_persistent_savings_tokens_saved_total 5678900

# HELP headroom_latency_ms_sum Sum of request latency in milliseconds
headroom_latency_ms_sum 152300
# HELP headroom_latency_ms_count Count of latency samples
headroom_latency_ms_count 1234

# HELP headroom_provider_cache_hit_requests_total Requests that read from the provider's prompt cache
headroom_provider_cache_hit_requests_total{provider="anthropic"} 456

# HELP headroom_requests_failed_total Requests that failed upstream (4xx and 5xx, excluding 429), by provider
headroom_requests_failed_total{provider="anthropic"} 3

# HELP headroom_requests_rate_limited_total Requests rejected with 429, by who rejected them (headroom=our own limiter, upstream=the provider)
headroom_requests_rate_limited_total{source="headroom"} 0
headroom_requests_rate_limited_total{source="upstream"} 12
```

<Callout type="warn" title="requests_total is completed requests, not all traffic">
`headroom_requests_total` counts requests that **completed**. A request that ended in a 4xx,
5xx or 429 lands in `headroom_requests_failed_total` / `headroom_requests_rate_limited_total`
and is not in `requests_total` — so a failure rate must add `failed` back into its own
denominator. `headroom_inbound_requests_total` is the all-traffic counter.

`headroom_requests_failed_total` gained a `provider` label and
`headroom_requests_rate_limited_total` a `source` label, so unaggregated queries on them now
return several series. `sum without (provider) (...)` and `sum without (source) (...)`
reproduce the previous single-series behaviour.
</Callout>

## Prometheus Metrics (cont. 1)

<Callout type="warn" title="No percentile buckets on /metrics">
There are no Prometheus histogram buckets for compression ratio or latency — build percentiles or averages from `_sum` / `_count` pairs (`headroom_latency_ms_sum`, `headroom_latency_ms_count`, and so on), or use the `headroom perf` CLI for real p95/p99.
</Callout>
