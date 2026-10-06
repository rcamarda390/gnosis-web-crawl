---
title: "Complexity Router: In the log explorer"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: In the log explorer."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-10", "bifrost-features-governance-complexity-router-12"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: In the log explorer.

## In the log explorer

The log detail view shows **Complexity Tier** (as a colored badge), **Complexity Mechanism**, and **Complexity Score** in the request overview. The logs filter sidebar can filter by **Complexity Tier** and **Complexity Mechanism**, so you can audit how traffic is being distributed and spot mis-classifications to tune your phrase lists or similarity floor. The same filters are available on the logs API as comma-separated query parameters:

```bash theme={null}
curl "http://localhost:8080/api/logs?complexity_tiers=COMPLEX&complexity_mechanisms=semantic"
```

<Note>
  The raw `complexity_score` is displayed but not filterable; tier and mechanism are the supported filter dimensions. The mechanism filter offers `semantic`, `llm`, `session`, and `skipped`. Legacy `REASONING` tiers remain available in the logs filter.
</Note>

## In telemetry

The tier and mechanism are also emitted as the span attributes `bifrost.complexity_tier` and `bifrost.complexity_mechanism`, and as low-cardinality labels on Prometheus metrics. The raw score is emitted as the span attribute `bifrost.complexity_score` and stored in request logs, but deliberately excluded from metrics because it has unbounded cardinality.

Semantic routing's own embedding overhead is tracked separately with two Prometheus counters, labeled by the embedding provider, model, and `phase` (`request` classification vs `warmup` exemplar embedding):

* `bifrost_routing_embedding_requests_total`
* `bifrost_routing_embedding_cost_total` (USD; recorded whether or not `count_toward_budgets` is set)

The LLM fallback classifier's own completion overhead is tracked separately too, with two Prometheus counters labeled by the fallback provider and model (no `phase` label; the fallback has no warmup):

* `bifrost_routing_llm_requests_total`
* `bifrost_routing_llm_cost_total` (USD; recorded whether or not `count_toward_budgets` is set)

See [Telemetry](../telemetry) and [Prometheus](../observability/prometheus) for the full attribute and label reference.

***

## No tier is ever published (everything is `skipped`)

The most common cause is that semantic classification is not configured. Without a configured semantic classifier, no fallback runs either; the LLM fallback only ever engages after semantic classification has actually been invoked, never as a substitute for missing semantic configuration. Check the classifier status badge or `GET /api/routing/complexity-analyzer-status`:

* `disabled`: set an embedding provider and model, and make sure the provider has an enabled key.
* `warming`: warmup is embedding the reference phrases. If `serving_previous` is true, the last good generation remains available while it runs.
* `failed`: check server logs for the provider or vector-store failure. If `serving_previous` is true, the last good generation is still serving while you fix the configuration.

If semantic classification is configured and ready, but individual requests still land as skipped (a near miss, a timeout), consider configuring the [LLM fallback classifier](#llm-fallback-classifier) instead of leaving those requests unclassified.

Also verify a routing rule actually references `complexity_tier`; classification runs lazily and never runs otherwise.

## Setting `fallback` to `llm` is rejected

Semantic classification's `fallback` field requires a companion `llm` block with at least `provider` and `model` set; the update endpoint rejects `fallback: "llm"` without one. Configure the LLM fallback classifier (Web UI: the **Fallback classifier** section inside the embedding sheet; API/config.json: the `llm` block) before or in the same request that sets `fallback` to `llm`.

## LLM fallback times out or never runs

Check `llm.state` on `GET /api/routing/complexity-analyzer-status`: `disabled` means no `llm` block is saved. If it's `ready` but classifications still show `complexity_mechanism: skipped`, check `llm.timeout`: the fallback model may be too slow for the configured budget. Provider errors and timeouts are recorded in the routing decision logs alongside the cause.
