---
title: "Prometheus: Bifrost LLM Metrics"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prometheus: Bifrost LLM Metrics."
relates_to: ["bifrost-features-observability-prometheus", "bifrost-features-observability-prometheus-2", "bifrost-features-observability-prometheus-4"]
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prometheus: Bifrost LLM Metrics.

## Bifrost LLM Metrics

| Metric | Type | Description |
| - | - | - |
| `bifrost_upstream_requests_total` | Counter | Total requests to LLM providers |
| `bifrost_upstream_latency_seconds` | Histogram | Provider request latency |
| `bifrost_overhead_latency_microseconds` | Histogram | Total Bifrost overhead per request in microseconds (Bifrost's own work, excluding upstream provider time) |
| `bifrost_overhead_component_microseconds` | Histogram | That same overhead broken down by internal component via the `overhead_component` label. Opt-in, and populated only when tracing is active — see [Overhead Breakdown](#overhead-breakdown) |
| `bifrost_success_requests_total` | Counter | Successful provider requests |
| `bifrost_error_requests_total` | Counter | Failed requests, by raw `status_code` and normalized `error_type` — see [Error Types](#error-types) |
| `bifrost_input_tokens_total` | Counter | Total input tokens processed |
| `bifrost_output_tokens_total` | Counter | Total output tokens generated |
| `bifrost_cost_total` | Counter | Total cost in USD |
| `bifrost_cache_hits_total` | Counter | Cache hits by type |
| `bifrost_stream_first_token_latency_seconds` | Histogram | Time to first token (streaming) |
| `bifrost_stream_inter_token_latency_seconds` | Histogram | Inter-token latency (streaming) |
| `bifrost_active_requests` | Gauge | LLM requests currently in-flight (labeled by `method` only) |
| `bifrost_provider_key_up` | Gauge | Per-key health. `1` after a successful attempt, `0` after a failed attempt. Labels: `provider`, `key_id`, `key_name`. |
| `bifrost_key_rotation_events_total` | Counter | Key rotations triggered by per-key failures — rate-limit (429), auth (401/403), or billing (402) — see below <sup>v1.5.0-prerelease4+</sup> |
| `bifrost_request_retries` | Histogram | Number of retries used per request (observed once per request; buckets `0,1,2,3,5,10`). |

## Bifrost LLM Metrics (cont. 1)

| Metric | Type | Description |
| - | - | - |
| `bifrost_routing_embedding_requests_total` | Counter | Embedding calls made by semantic complexity routing. Labels: `provider`, `model` (the embedding provider/model, not the request's), `phase` (`request` classification vs `warmup` exemplar embedding). |
| `bifrost_routing_embedding_cost_total` | Counter | Cost in USD of semantic routing embeddings (same labels as above). Recorded regardless of whether embedding usage counts toward budgets. |

## Error Types

`bifrost_error_requests_total` carries two error dimensions. `status_code` is the raw fact. `error_type` is the normalized interpretation: a closed, low-cardinality vocabulary that answers **whose fault was it**, which is what alarms actually need.

Values are prefixed by fault domain, so a success-rate alarm that should ignore caller mistakes is one clause rather than a list of reasons that grows over time:

```promql theme={null}
# Failure rate, excluding faults the caller caused
sum(rate(bifrost_error_requests_total{error_type!~"caller_.*"}[5m]))
  / sum(rate(bifrost_upstream_requests_total[5m]))

# What are callers getting wrong, and which teams
sum by (error_type, team_name, model) (rate(bifrost_error_requests_total{error_type=~"caller_.*"}[5m]))

# Our policy refusals vs the upstream's
sum by (error_type) (rate(bifrost_error_requests_total{error_type=~"policy_.*|provider_.*"}[5m]))
```

#### Vocabulary

The set is closed, so this list is exhaustive. **Declared** values are stated by the code that produced the failure — it knew the reason, so there is no guessing. **Inferred** values are derived from the upstream's status code, because a provider's own error vocabulary cannot be trusted to mean the same thing twice. Three values are both. `caller_cancelled` and `provider_timeout` are named by the code that recognises them and are also implied by status 499 and 504. `bifrost_internal` is named on the paths that recognise themselves and is otherwise the fallback for a Bifrost-origin failure that named nothing.
