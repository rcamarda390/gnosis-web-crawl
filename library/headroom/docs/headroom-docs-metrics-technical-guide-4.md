---
title: "Headroom Metrics — Dashboard Guide: Attribution — where savings came from"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Headroom Metrics — Dashboard Guide: Attribution — where savings came from."
relates_to:
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-3.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-5.md
---

# Headroom Metrics — Dashboard Guide

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Headroom Metrics — Dashboard Guide: Attribution — where savings came from.

## Attribution — where savings came from

| Metric | What it shows |
|---|---|
| headroom_savings_attributed_tokens_total{source,realized} | Tokens saved, broken out by named source. source="tool_search" is tool-schema deferral. |
| headroom_savings_attributed_usd_total{source,realized} | Dollars saved by source. Gauge, can go negative — don't rate() it. |
| headroom_savings_attribution_events_total{source,realized} | How often each source contributed. |
| headroom_waste_signal_tokens_total{signal} | Wasteful patterns *detected* in the input — json_bloat, base64, repetition, reread… This is diagnosis, not savings. |

These rows *explain* the headline total — they are never added to it.

## Compression internals

| Metric | What it shows |
|---|---|
| headroom.compression.tokens.input *(OTel)* | Tokens going into the compression pipeline. |
| headroom.compression.tokens.output *(OTel)* | Tokens coming out. |
| headroom.compression.tokens.saved *(OTel)* | The difference. Pipeline-level view of compression only. |
| headroom.compression.runs *(OTel)* | Pipeline executions. Note: per pipeline run, not per request. |
| headroom.compression.pipeline.duration *(OTel, seconds)* | How long the pipeline took. |
| headroom.compression.transforms{transform} *(OTel)* | Which transforms fired. High cardinality — drop or aggregate at the collector. |

## Five things that will break a dashboard

1. Only savings counters survive a restart. 55 of 60 Prometheus families reset to zero when the proxy restarts. Only headroom_persistent_savings_* is durable, and it needs HEADROOM_WORKSPACE_DIR on a persistent volume — otherwise it resets on every deploy.

2. No percentiles anywhere. Use means. See the latency section.

3. headroom_latency_ms measures differently for streaming. On streaming requests the timer starts *after* compression, so end-to-end is latency + overhead. On non-streaming it's just latency. Don't mix both in one panel.

4. A 5xx erases its own savings. Requests that fail upstream are dropped from every savings and token counter. During a provider incident, savings rates look artificially clean while throughput falls.

5. /metrics needs auth if you set a proxy token. With HEADROOM_PROXY_TOKEN set, any non-loopback scraper must send Authorization: Bearer <token> (or X-Headroom-Proxy-Token: <token>). Loopback is always exempt. The proxy removes the token from every request before forwarding it, so it never reaches a model provider.

## Metrics the docs mention that don't exist

If panels came back empty, this is probably why. These names appear in the published docs but not in the code:

headroom_compression_ratio · headroom_latency_seconds (and _bucket) · headroom_cache_hits_total · headroom_cache_misses_total · headroom_cost_usd_total · the mode="optimize" label on headroom_requests_total

The shipped examples/grafana/headroom-dashboard.json also filters every panel on pool and hook labels that no metric emits — the dropdowns will be permanently empty. Its metric names are otherwise correct.
