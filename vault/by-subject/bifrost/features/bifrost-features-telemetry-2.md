---
title: "Telemetry: Upstream Provider Metrics (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Telemetry: Upstream Provider Metrics (cont. 1)."
relates_to: ["bifrost-features-telemetry", "bifrost-features-telemetry-3"]
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Telemetry: Upstream Provider Metrics (cont. 1).

## Upstream Provider Metrics (cont. 1)

| Metric | Type | Description | Labels |
| - | - | - | - |
| `bifrost_key_rotation_events_total` | Counter | Key rotations triggered by per-key failures — rate-limit (429), auth (401/403), or billing (402) — one increment per actual swap | `provider`, `requested_model`, `key_id`, `key_name`, `fail_reason` |
| `bifrost_request_retries` | Histogram | Number of retries used per request (observed once per request; buckets `0,1,2,3,5,10`). | Base Labels |
| `bifrost_routing_embedding_requests_total` | Counter | Embedding calls made by semantic complexity routing | `provider`, `model`, `phase` (`request` or `warmup`) |
| `bifrost_routing_embedding_cost_total` | Counter | Cost in USD of semantic complexity routing embeddings | `provider`, `model`, `phase` (`request` or `warmup`) |

Base Labels:

## Upstream Provider Metrics (cont. 2)

* `provider`: AI provider name (e.g., `openai`, `anthropic`, `azure`)
* `model`: Model name (e.g., `gpt-4o-mini`, `claude-3-sonnet`)
* `alias`: Alias resolved to this model (empty if none)
* `method`: Request type (`chat`, `text`, `embedding`, `speech`, `transcription`)
* `virtual_key_id`: Virtual key ID
* `virtual_key_name`: Virtual key name
* `routing_engine_used`: Comma-separated routing engines used (`routing-rule`, `governance`, `loadbalancing`, `model-catalog`, `core`). `core` is emitted when the Bifrost orchestrator itself makes a routing decision — i.e. a fallback transition or a retry transition.
* `routing_rule_id`: Routing rule ID that matched the request
* `routing_rule_name`: Routing rule name that matched the request
* `complexity_tier`: Complexity tier used for routing (`SIMPLE` / `MEDIUM` / `COMPLEX`); empty when no routing rule referenced `complexity_tier`
* `complexity_mechanism`: How the effective complexity tier was determined (`semantic`, `llm`, `session`, or `skipped` when no tier was produced). The raw complexity score is deliberately not a label because it has unbounded cardinality; it is recorded in request logs and traces
* `selected_key_id`: ID of the key that successfully served the request (empty string `""` on final errors)
* `selected_key_name`: Name of the key that successfully served the request (empty string `""` on final errors)
* `fallback_index`: Fallback index (0 for first attempt, 1 for second attempt, etc.)
* `team_id` / `team_name`: Team identifiers (empty when governance is not used)
* `customer_id` / `customer_name`: Customer identifiers (empty when governance is not used)
* custom labels: Custom labels configured in the Bifrost configuration

`user_id` / `user_name` are not Base Labels. They are opt-in via the telemetry plugin's `user_labels_enabled` config field, because user identity has unbounded cardinality and multiplies series count. See [Prometheus → User Labels](/features/observability/prometheus#user-labels).

## Upstream Provider Metrics (cont. 3)

<Note>
  `bifrost_overhead_component_microseconds` is off by default. Enable it with the telemetry plugin's `overhead_breakdown_enabled` config field (a sibling of `metrics_enabled`). It carries the Base Labels above plus an `overhead_component` label whose value is one of ten fixed categories (`serialization`, `conversion`, `plugins`, `middleware`, `routing`, `processing`, `networking`, `streaming`, `miscellaneous`, `other`), the same categories the Bifrost UI's log-detail overhead breakdown groups into; summing the components for a given label set reconstructs `bifrost_overhead_latency_microseconds`. Because the breakdown is derived from completed trace spans, it only populates when tracing is active for the request. See [Prometheus → Overhead Breakdown](/features/observability/prometheus#overhead-breakdown).
</Note>

## Streaming Metrics

These metrics capture latency characteristics specific to streaming responses:

| Metric | Type | Description | Labels |
| - | - | - | - |
| `bifrost_stream_first_token_latency_seconds` | Histogram | Time from request start to first streamed token | Base Labels |
| `bifrost_stream_inter_token_latency_seconds` | Histogram | Latency between subsequent streamed tokens | Base Labels |
