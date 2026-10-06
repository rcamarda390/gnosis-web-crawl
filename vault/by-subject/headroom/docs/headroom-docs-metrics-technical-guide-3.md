---
title: "Headroom Metrics — Dashboard Guide: `headroom_requests_total` is a denominator, not traffic (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Headroom Metrics — Dashboard Guide: `headroom_requests_total` is a denominator, not traffic (cont. 1)."
relates_to: ["headroom-docs-metrics-technical-guide", "headroom-docs-metrics-technical-guide-2", "headroom-docs-metrics-technical-guide-4"]
---

# Headroom Metrics — Dashboard Guide

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Headroom Metrics — Dashboard Guide: `headroom_requests_total` is a denominator, not traffic (cont. 1).

## `headroom_requests_total` is a denominator, not traffic (cont. 1)

```promql
# Failure rate. The denominator deliberately re-adds `failed`: a failed request
# is NOT in headroom_requests_total, so requests_total alone is successes-only.
rate(headroom_requests_failed_total[5m])
  / clamp_min(rate(headroom_requests_total[5m]) + rate(headroom_requests_failed_total[5m]), 1)

# Failure rate by provider — which upstream is actually broken.
sum by (provider) (rate(headroom_requests_failed_total[5m]))
  / clamp_min(
      sum by (provider) (rate(headroom_requests_by_provider[5m]))
        + sum by (provider) (rate(headroom_requests_failed_total[5m])),
      1
    )

# Who is throttling you: your own limiter (raise the cap) vs the provider
# (back off, shard keys). Alert on these separately — they are different actions.
sum by (source) (rate(headroom_requests_rate_limited_total[5m]))

# Provider throttling only — the one that means "slow down".
rate(headroom_requests_rate_limited_total{source="upstream"}[5m])

# Savings silently stopped
sum by (reason) (rate(headroom_compression_failed_total[5m]))

# Traffic mix
sum by (provider) (rate(headroom_requests_by_provider[5m]))
```

## `headroom_requests_total` is a denominator, not traffic (cont. 2)

> **Migration — these two counters gained labels.** `headroom_requests_failed_total` is now
> labelled by `provider` and `headroom_requests_rate_limited_total` by `source`, so an
> unaggregated query that used to return one series now returns several, and a panel or
> alert that graphed the bare counter will fan out into one line per label value.
> `sum without (provider) (rate(headroom_requests_failed_total[5m]))` and
> `sum without (source) (rate(headroom_requests_rate_limited_total[5m]))` reproduce the old
> single-series behaviour exactly. Both `source` series are exported from process start
> (including at zero); `failed` exports one series per provider that has actually failed, so
> it has no series at all until the first failure.
>
> The same split is available outside Prometheus: `/stats` carries
> `requests.rate_limited_by_source` and `requests.failed_by_provider` alongside the
> unlabelled `requests.rate_limited` / `requests.failed` totals (which are unchanged), the
> lifetime aggregate carries the same two maps, and the OTel counters
> `headroom.proxy.requests.rate_limited` / `.failed` carry `source` / `provider` attributes.

---

## Anthropic subscription panel

Only if you're on an Anthropic OAuth/subscription plan. OTel only, gauges, no labels.

| Metric | What it shows |
|---|---|
| `headroom.subscription.5h_utilization_pct` | How much of the 5-hour rate-limit window is used (0–100). |
| `headroom.subscription.7d_utilization_pct` | Same for the 7-day window. |
| `headroom.subscription.5h_seconds_to_reset` | Seconds until the 5-hour window resets. |
| `headroom.subscription.7d_seconds_to_reset` | Seconds until the 7-day window resets. |
| `headroom.subscription.overage_usd` | Extra-usage credits consumed, in dollars. |

---

## Attribution — where savings came from

| Metric | What it shows |
|---|---|
| `headroom_savings_attributed_tokens_total{source,realized}` | Tokens saved, broken out by named source. `source="tool_search"` is tool-schema deferral. |
| `headroom_savings_attributed_usd_total{source,realized}` | Dollars saved by source. **Gauge, can go negative** — don't `rate()` it. |
| `headroom_savings_attribution_events_total{source,realized}` | How often each source contributed. |
| `headroom_waste_signal_tokens_total{signal}` | Wasteful patterns *detected* in the input — `json_bloat`, `base64`, `repetition`, `reread`… This is diagnosis, **not savings**. |

These rows *explain* the headline total — they are never added to it.

---
