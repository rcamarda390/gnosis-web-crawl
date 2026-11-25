---
title: "Observability — proxy metrics: Phase H canary gate"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Observability — proxy metrics: Phase H canary gate."
relates_to:
  - by-subject/headroom/docs/headroom-docs-observability.md
  - by-subject/headroom/docs/headroom-docs-observability-3.md
---

# Observability — proxy metrics

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Observability — proxy metrics: Phase H canary gate.

## Phase H canary gate

The canary script that decides "ship Rust, retire Python" uses
all four of these queries against proxy_cache_hit_rate_per_session
to confirm parity vs the Python baseline. A single percentile is
not enough — a regression that only shows up at the tail (a small
class of long sessions losing cache hits) would slip through a
median-only check.

```promql
# p50, p95, p99 of cache hit rate over the last 5 minutes, per provider.
histogram_quantile(0.50, sum by (provider, le) (rate(proxy_cache_hit_rate_per_session_bucket{provider!="__init__"}[5m])))
histogram_quantile(0.95, sum by (provider, le) (rate(proxy_cache_hit_rate_per_session_bucket{provider!="__init__"}[5m])))
histogram_quantile(0.99, sum by (provider, le) (rate(proxy_cache_hit_rate_per_session_bucket{provider!="__init__"}[5m])))

# Mean cache hit rate over the last 5 minutes, per provider. The
# `sum / count` form is the cleanest "average without a quantile"
# query and is what the Python baseline reports.
sum by (provider) (rate(proxy_cache_hit_rate_per_session_sum{provider!="__init__"}[5m]))
  /
sum by (provider) (rate(proxy_cache_hit_rate_per_session_count{provider!="__init__"}[5m]))
```

The canary fails if ANY of p50, p95, p99, or mean regresses
below the Python baseline for any provider over the canary window.

## Other common queries

```promql
# Cache-safety alarm. Should always be 0 (post-`__init__` row).
sum(rate(proxy_passthrough_bytes_modified_total{path!="__init__"}[5m]))

# Per-strategy compression value at p50 (post-H1 fix: each strategy
# reports its own before/after; pre-fix this was the same aggregate
# ratio repeated per strategy).
histogram_quantile(0.50, sum by (strategy, le) (rate(proxy_compression_ratio_by_strategy_bucket{strategy!="__init__"}[1h])))

# Per-strategy compression value at p95 and p99 (catch outlier
# strategies that fail to shrink at the tail).
histogram_quantile(0.95, sum by (strategy, le) (rate(proxy_compression_ratio_by_strategy_bucket{strategy!="__init__"}[1h])))
histogram_quantile(0.99, sum by (strategy, le) (rate(proxy_compression_ratio_by_strategy_bucket{strategy!="__init__"}[1h])))

# Strategies that ran but failed the token-check (compressor ran
# but its output was not strictly smaller, so the original was
# kept). High rate here means the compressor needs tuning.
sum by (strategy) (rate(proxy_compression_rejected_by_token_check_total{strategy!="__init__"}[1h]))

# Upstream rate-limit headroom (smaller = closer to throttle).
proxy_rate_limit_remaining_tokens{provider="anthropic"}

# Image-redaction rate (Python-side).
rate(proxy_image_generation_call_log_redacted_total[5m])
```

All queries above include a {... != "__init__"} filter so the
sentinel zero-rows the boot-touch contract emits do not skew the
result. See "Wiring → H3 force-zero" below.

## Wiring

Every metric registration is OnceLock-backed and lazy: the first
call to a *_counter() / *_gauge() / *_histogram() helper
registers the family with the shared registry. handle_metrics
force-touches every Phase G PR-G3 family before scraping.

## H3 force-zero

The prometheus crate v0.13 skips empty MetricVecs from gather()
entirely — neither HELP/TYPE lines nor rows appear until the
family has been incremented at least once with a label tuple.
Operators expect to see the catalogue from boot, so
handle_metrics increments each counter / gauge MetricVec by 0
under a sentinel __init__ label tuple before the first scrape.
HELP/TYPE then surface from boot and dashboards/alarms see a
predictable scrape shape.

Counters with the __init__ label increment by 0, so the
alarm-able "must stay 0" semantic of
proxy_passthrough_bytes_modified_total is preserved (the family
becomes visible, the rate stays 0). PromQL queries should filter
{... != "__init__"} so the sentinel rows are excluded from
aggregations (the catalogue above does this).

Histograms are NOT force-zeroed: a synthetic observe(0.0) would
contribute a real sample to the per-label distribution and pollute
percentile readings. The two histogram families
(proxy_cache_hit_rate_per_session and
proxy_compression_ratio_by_strategy) only surface in the scrape
after the first real session, by design.
