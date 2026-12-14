---
title: "Read Agent Logs: Export to observability connectors (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/observability.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Read Agent Logs: Export to observability connectors (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-3.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-observability-5.md
---

# Read Agent Logs

> Source: https://docs.getbifrost.ai/features/agent-gateway/observability.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Read Agent Logs: Export to observability connectors (cont. 1).

## Export to observability connectors (cont. 1)

| Connector | Agent Gateway representation |
| - | - |
| [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md) | Operation spans, stream events, structured content, optional raw HTTP bodies, and operation-duration metrics. |
| [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) | Duration histogram with operation counts, errors, and latency distributions. No message bodies. |
| [Maxim](by-subject/bifrost/features/bifrost-features-observability-maxim.md) | Traces and operation spans with input/output, tags, errors, and streaming events. |
| [Datadog](by-subject/bifrost/features/bifrost-features-observability-datadog.md) | APM spans, LLM Observability agent spans, and operation-duration metrics. |
| [BigQuery](by-subject/bifrost/features/bifrost-features-observability-bigquery.md) | Rows with agent/task fields, structured input/output, and optional raw HTTP bodies. |
| [Pub/Sub](by-subject/bifrost/features/bifrost-features-observability-pubsub.md) | JSON traces with operation spans, structured content, and stream events. |
| [Kafka](by-subject/bifrost/features/bifrost-features-observability-kafka.md) | JSON traces with operation spans, structured content, and stream events. |
| [Splunk](by-subject/bifrost/features/bifrost-features-observability-splunk.md) | Flattened operation events with input/output and operation-duration metrics. |

## Content and correlation

Structured content includes request messages, returned tasks and artifacts, and accumulated streaming output when available. Content suppression on a virtual key or project applies to exports, and connectors with a disable_content_logging setting can suppress bodies for that destination. Metadata and metrics remain available. The global log-store content setting and raw-capture setting do not replace connector content controls.

Raw HTTP capture is separate from structured content. OTel and BigQuery require their existing export_raw_payloads opt-in in addition to Agent Gateway capture. Maxim, Datadog, Kafka, Pub/Sub, and Splunk do not export those raw carriers. Prometheus exports no bodies. gRPC operations have structured content but no raw HTTP capture.

Incoming traceparent and x-bf-session-id headers provide distributed trace and session correlation for HTTP and gRPC requests. The A2A context ID remains a separate conversation identifier. To link the agent's subsequent LLM and MCP calls in Bifrost, continue to [send the correlation headers](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md) described above. Task and session IDs stay in traces or logs rather than operation-duration metric labels.
