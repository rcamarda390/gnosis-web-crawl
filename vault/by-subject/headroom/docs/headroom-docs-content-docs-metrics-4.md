---
title: "Metrics & Monitoring: Cost Tracking"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Metrics & Monitoring: Cost Tracking."
relates_to: ["headroom-docs-content-docs-metrics", "headroom-docs-content-docs-metrics-3"]
---

# Metrics & Monitoring

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/metrics.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Metrics & Monitoring: Cost Tracking.

## Cost Tracking

### Budget Alerts

Set a budget limit in the proxy:

```bash
headroom proxy --budget 10.00
```

When the budget is exceeded, requests return a budget exceeded error, the `/stats` endpoint shows budget status, and logs indicate the budget state.

### Measured vs Estimated Spend

Every cost record carries a *basis* — where its input-token count came from. When a provider response includes a usage breakdown, the basis is `measured`. When it doesn't, Headroom substitutes its own `tokens_sent` count so input cost isn't dropped from the budget, and the record's basis is `estimated`. Headroom logs one warning per model the first time this happens.

`/stats` keeps the two separable under `cost.budget_basis`:

```json
{
  "cost": {
    "budget_limit_usd": 10.0,
    "budget_period": "daily",
    "budget_estimated_basis": "count",
    "budget_basis": {
      "total_usd": 3.1400,
      "measured_usd": 2.9000,
      "estimated_usd": 0.2400,
      "estimated_pct": 7.6,
      "records": 412,
      "estimated_records": 31
    }
  }
}
```

An estimate can drift in either direction, so you choose what it does to the hard limit:

```bash
headroom proxy --budget 10.00 --budget-estimated-basis count   # default
```

| Value | Effect |
|-------|--------|
| `count` | Estimated spend consumes the budget like measured spend. The default; matches historical behavior. |
| `ignore` | Estimated spend is still booked and reported, but only provider-reported spend consumes the budget. |
| `block` | Refuse requests once the period holds any estimated spend, rather than enforcing a hard limit against a guess. |

Env: `HEADROOM_BUDGET_ESTIMATED_BASIS`. `headroom doctor` reports the estimated share alongside the budget check.

## Key Metrics to Monitor

| Metric | What It Tells You | Target |
|--------|-------------------|--------|
| `headroom_tokens_saved_total` | Runtime tokens saved since this proxy process started | Higher is better |
| `headroom_persistent_savings_tokens_saved_total` | Durable lifetime tokens saved from `/stats.persistent_savings` | Higher is better |
| `headroom_overhead_ms_sum` / `headroom_overhead_ms_count` | Mean latency Headroom itself adds (there are no percentile buckets — see the callout above) | Low is better |
| `headroom_provider_cache_hit_requests_total` / `headroom_provider_cache_requests_total` | Cache effectiveness, by provider | >20% is good |
| `headroom_requests_failed_total{provider}` | Reliability — upstream **4xx and 5xx** (429s are counted separately), attributed to the provider that failed | 0 |
| `headroom_requests_rate_limited_total{source}` | Throttling — `source="headroom"` is Headroom's own rate limiter, `source="upstream"` is the provider's | 0 |

## Grafana Dashboard

A dashboard template ships in
[`examples/grafana/headroom-dashboard.json`](https://github.com/headroomlabs-ai/headroom/blob/main/examples/grafana/headroom-dashboard.json).
Its metric names match `/metrics`, but every panel query filters on a `pool` label
(e.g. `headroom_tokens_saved_total{pool=~"..."}`) that no metric in
`headroom/proxy/prometheus_metrics.py` actually emits, so the panel dropdowns come up
empty on import. Edit the queries to drop the `pool=~"..."` filter, or use the ad-hoc
queries below instead.

Example ad-hoc queries against the same metric family:

| Panel | PromQL |
|-------|--------|
| Runtime Tokens Saved | `headroom_tokens_saved_total` |
| Lifetime Tokens Saved | `headroom_persistent_savings_tokens_saved_total` |
| Mean Headroom Overhead | `rate(headroom_overhead_ms_sum[5m]) / rate(headroom_overhead_ms_count[5m])` |
| Cache Hit Rate (by provider) | `sum by (provider) (rate(headroom_provider_cache_hit_requests_total[5m])) / sum by (provider) (rate(headroom_provider_cache_requests_total[5m]))` |
