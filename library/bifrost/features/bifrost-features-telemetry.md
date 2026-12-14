---
title: "Telemetry"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Telemetry."
relates_to:
  - by-subject/bifrost/features/bifrost-features-telemetry-2.md
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Telemetry.

> Comprehensive Prometheus-based monitoring for Bifrost Gateway with custom metrics and labels.

## Overview

Bifrost provides built-in telemetry and monitoring capabilities through Prometheus metrics collection. The telemetry system tracks both HTTP-level performance metrics and upstream provider interactions, giving you complete visibility into your AI gateway's performance and usage patterns.

Key Features:

* Prometheus Integration - Native metrics collection at /metrics endpoint
* Comprehensive Tracking - Success/error rates, token usage, costs, and cache performance
* Custom Labels - Configurable dimensions for detailed analysis
* Dynamic Headers - Runtime label injection via x-bf-dim-* headers
* Cost Monitoring - Real-time tracking of AI provider costs in USD
* Cache Analytics - Direct and semantic cache hit tracking
* Async Collection - Zero-latency impact on request processing
* Multi-Level Tracking - HTTP transport + upstream provider metrics

The telemetry plugin operates asynchronously to ensure metrics collection doesn't impact request latency or connection performance.

## HTTP Transport Metrics

These metrics track all incoming HTTP requests to Bifrost:

| Metric | Type | Description |
| - | - | - |
| http_requests_total | Counter | Total number of HTTP requests |
| http_request_duration_seconds | Histogram | Duration of HTTP requests |
| http_request_size_bytes | Histogram | Size of incoming HTTP requests |
| http_response_size_bytes | Histogram | Size of outgoing HTTP responses |

Labels:

* path: HTTP endpoint path
* method: HTTP verb (e.g., GET, POST, PUT, DELETE)
* status: HTTP status code
* custom labels: Custom labels configured in the Bifrost configuration

## Upstream Provider Metrics

These metrics track requests forwarded to AI providers:

| Metric | Type | Description | Labels |
| - | - | - | - |
| bifrost_upstream_requests_total | Counter | Total requests forwarded to upstream providers | Base Labels, custom labels |
| bifrost_success_requests_total | Counter | Total successful requests to upstream providers | Base Labels, custom labels |
| bifrost_error_requests_total | Counter | Total failed requests, by effective status and normalized reason | Base Labels, status_code, error_type, custom labels |
| bifrost_upstream_latency_seconds | Histogram | Time one attempt spent in outbound HTTP calls and reading the provider's stream, retries included. Excludes provider queue wait. WebSocket and realtime turns are timed from the pre-hook to the post-hook | Base Labels, is_success, custom labels |
| bifrost_provider_queue_wait_seconds | Histogram | Time one attempt waited for a provider worker, including a blocking enqueue on a full queue | Base Labels, custom labels |
| bifrost_overhead_latency_microseconds | Histogram | Total Bifrost overhead per request in microseconds (Bifrost's own work, excluding upstream provider time) | Base Labels, custom labels |
| bifrost_overhead_component_microseconds | Histogram | Same overhead broken down by internal component. Opt-in via overhead_breakdown_enabled; populated only when tracing is active | Base Labels, overhead_component, custom labels |
| bifrost_input_tokens_total | Counter | Total input tokens sent to upstream providers | Base Labels, custom labels |
| bifrost_output_tokens_total | Counter | Total output tokens received from upstream providers | Base Labels, custom labels |
| bifrost_cache_hits_total | Counter | Total cache hits by type (direct/semantic) | Base Labels, cache_type, custom labels |
| bifrost_cost_total | Counter | Total cost in USD for upstream provider requests | Base Labels, custom labels |
| bifrost_active_requests | Gauge | LLM requests currently in-flight | method |
