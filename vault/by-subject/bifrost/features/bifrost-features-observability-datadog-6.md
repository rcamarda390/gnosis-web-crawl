---
title: "Datadog: Metrics Reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Datadog: Metrics Reference."
relates_to: ["bifrost-features-observability-datadog", "bifrost-features-observability-datadog-5", "bifrost-features-observability-datadog-7"]
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Datadog: Metrics Reference.

## Metrics Reference

The plugin emits the following metrics to Datadog:

| Metric | Type | Description | Tags |
| - | - | - | - |
| `bifrost.requests.total` | Counter | Total LLM requests | provider, model, method |
| `bifrost.success.total` | Counter | Successful requests | provider, model, method |
| `bifrost.errors.total` | Counter | Failed requests | provider, model, method, reason |
| `bifrost.latency.seconds` | Histogram | Request latency distribution | provider, model, method |
| `bifrost.tokens.input` | Counter | Input/prompt tokens consumed | provider, model |
| `bifrost.tokens.output` | Counter | Output/completion tokens generated | provider, model |
| `bifrost.tokens.total` | Counter | Total tokens (input + output) | provider, model |
| `bifrost.request.cost.usd` | Distribution | Per-request cost in USD | provider, model |
| `bifrost.cache.hits` | Counter | Cache hits | provider, model, cache\_type |
| `bifrost.stream.first_token_latency` | Histogram | Time to first token (streaming) | provider, model |
| `bifrost.stream.inter_token_latency` | Histogram | Inter-token latency (streaming) | provider, model |
| `bifrost.mcp.client.operation.duration` | Histogram | Duration of an MCP tool call (mirrors the OTel semconv `mcp.client.operation.duration`) | mcp\_method, mcp\_tool\_name, network\_transport, error\_type, virtual\_key\_id, virtual\_key\_name, team\_id, team\_name, customer\_id, customer\_name, business\_unit\_id, business\_unit\_name, project\_id, project\_name |

## Migrating from `bifrost.cost.usd`

The cost metric was renamed from `bifrost.cost.usd` to `bifrost.request.cost.usd`, and its type changed from **Gauge** to **Distribution**. The gauge was last-write-wins per flush window, so concurrent requests with the same tags collapsed to a single value and no query could recover the true total spend. The new name is required because Datadog permanently associates a metric name with its first-seen type per organization — orgs that previously received the gauge cannot receive the same name as a distribution.

**Affected assets:** any dashboards, monitors, saved views, or alerts that query `bifrost.cost.usd`.

**To migrate:**

1. Replace `bifrost.cost.usd` with `bifrost.request.cost.usd` in all queries.
2. Update aggregations for Distribution semantics — each sample is one request's cost:
   * Total spend: `sum:bifrost.request.cost.usd{*}` (do **not** append `.as_count()` or `.rollup(sum)`; the `sum:` aggregator already returns the additive total)
   * Per-request statistics: `avg:`, `max:`, or percentile aggregators
3. Recreate monitors and alerts on the new metric, adjusting thresholds if they assumed gauge behavior (the gauge systematically under-reported under concurrent load).

`bifrost.cost.usd` stops receiving data once the upgrade completes; during a rolling deploy both metrics receive data, so update dashboards at or shortly after the upgrade. Historical gauge data remains queryable under the old name for Datadog's standard retention window.

## Custom Tags

All metrics include your configured `custom_tags` plus automatic tags for:

* `provider` - LLM provider (openai, anthropic, etc.)
* `model` - Model name
* `method` - Type of request (chat, embedding, etc.)
* `bifrost_node` - Per-instance identity (`BIFROST_NODE_ID` if set, otherwise `hostname-pid`)
* plus Bifrost-context tags when available (virtual key, selected key, team, customer, fallback index, complexity tier/mechanism)

When a routing rule references `complexity_tier`, two additional tags are set:

* `complexity_tier` - The complexity tier the request was classified into: `SIMPLE`, `MEDIUM`, or `COMPLEX` (Datadog normalizes tag values to lowercase, so query as `simple`/`medium`/`complex`)
* `complexity_mechanism` - How the tier was classified: `semantic`, or `skipped` when classification ran but produced no tier

Use them to attribute cost, latency, and volume to classified complexity, e.g. `sum:bifrost.request.cost.usd{complexity_tier:complex} by {model}`. The raw complexity score is not exported as a metric tag because its cardinality is unbounded; it remains available in request logs and trace attributes.

***
