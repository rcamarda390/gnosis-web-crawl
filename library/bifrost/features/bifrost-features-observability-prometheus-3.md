---
title: "Prometheus: Bifrost LLM Metrics"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Bifrost LLM Metrics."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-2.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-4.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Bifrost LLM Metrics.

## Bifrost LLM Metrics

| Metric | Type | Description |
| - | - | - |
| bifrost_upstream_requests_total | Counter | Total requests to LLM providers |
| bifrost_upstream_latency_seconds | Histogram | Time one attempt spent in outbound HTTP calls and reading the provider's stream, retries included. Excludes provider queue wait. WebSocket and realtime turns are timed from the pre-hook to the post-hook |
| bifrost_provider_queue_wait_seconds | Histogram | Time one attempt waited for a provider worker, including a blocking enqueue on a full queue |
| bifrost_overhead_latency_microseconds | Histogram | Total Bifrost overhead per request in microseconds (Bifrost's own work, excluding upstream provider time) |
| bifrost_overhead_component_microseconds | Histogram | That same overhead broken down by internal component via the overhead_component label. Opt-in, and populated only when tracing is active — see Overhead Breakdown |
| bifrost_success_requests_total | Counter | Successful provider requests |
| bifrost_error_requests_total | Counter | Failed requests, by effective status_code and normalized error_type — see Error Types |
| bifrost_input_tokens_total | Counter | Total input tokens processed |
| bifrost_output_tokens_total | Counter | Total output tokens generated |
| bifrost_cost_total | Counter | Total cost in USD |
| bifrost_cache_hits_total | Counter | Cache hits by type |
| bifrost_stream_first_token_latency_seconds | Histogram | Time to first token (streaming) |
| bifrost_stream_inter_token_latency_seconds | Histogram | Inter-token latency (streaming) |
| bifrost_active_requests | Gauge | LLM requests currently in-flight (labeled by method only) |
| bifrost_provider_key_up | Gauge | Per-key health. 1 after a successful attempt, 0 after a failed attempt, except a failure that says nothing about the key's health (model_access, model_gone, region_blocked), which leaves it unchanged. Labels: provider, key_id, key_name. |

## Bifrost LLM Metrics (cont. 1)

| Metric | Type | Description |
| - | - | - |
| bifrost_key_rotation_events_total | Counter | Key rotations triggered by per-key failures (rate limit, rejected credential, exhausted quota, model this key cannot reach, retired model, region block), see below <sup>v1.5.0-prerelease4+</sup> |
| bifrost_request_retries | Histogram | Number of retries used per request (observed once per request; buckets 0,1,2,3,5,10). |
| bifrost_routing_embedding_requests_total | Counter | Embedding calls made by semantic complexity routing. Labels: provider, model (the embedding provider/model, not the request's), phase (request classification vs warmup exemplar embedding). |
| bifrost_routing_embedding_cost_total | Counter | Cost in USD of semantic routing embeddings (same labels as above). Recorded regardless of whether embedding usage counts toward budgets. |
| bifrost_routing_llm_requests_total | Counter | Chat completions made by the semantic router's LLM fallback. Labels: provider, model. |
| bifrost_routing_llm_cost_total | Counter | Cost in USD of those LLM fallback completions (same labels as above). Recorded regardless of whether usage counts toward budgets. |
