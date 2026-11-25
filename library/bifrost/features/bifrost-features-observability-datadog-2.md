---
title: "Datadog: Required Fields"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Required Fields."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-3.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Required Fields.

## Required Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| service_name | string | No | bifrost | Service name displayed in Datadog APM (supports env.VAR_NAME) |
| ml_app | string | No | (uses service_name) | ML application name for LLM Observability grouping (supports env.VAR_NAME) |
| agent_addr | string | No | localhost:8126 | Datadog Agent address as combined host:port (agent mode only, supports env.VAR_NAME). Overridden by agent_host when set |
| agent_host | string | No | - | Datadog Agent host, set separately from the port (agent mode only, supports env.VAR_NAME). Takes precedence over agent_addr |
| agent_port | string | No | 8126 | Datadog Agent port, used with agent_host (agent mode only, supports env.VAR_NAME) |
| dogstatsd_addr | string | No | localhost:8125 | DogStatsD server address as combined host:port (agent mode only, supports env.VAR_NAME). Overridden by dogstatsd_host when set |
| dogstatsd_host | string | No | - | DogStatsD server host, set separately from the port (agent mode only, supports env.VAR_NAME). Takes precedence over dogstatsd_addr |
| dogstatsd_port | string | No | 8125 | DogStatsD server port, used with dogstatsd_host (agent mode only, supports env.VAR_NAME) |
| env | string | No | - | Environment tag (e.g., production, staging) (supports env.VAR_NAME) |
| version | string | No | - | Service version tag (supports env.VAR_NAME) |
| custom_tags | object | No | - | Additional tags for all traces and metrics |
| enable_metrics | bool | No | true | Enable metrics emission |
| enable_traces | bool | No | true | Enable APM traces |
| enable_llm_obs | bool | No | true | Enable LLM Observability |
| otel_llmobs_conversion | string | No | disabled | Whether Datadog builds its own LLM Observability spans from Bifrost's traces. One of disabled, inherit, enabled. See Datadog-Side Conversion |

## Required Fields (cont. 1)

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| llmobs_gateway_mode | bool | No | false | Follow Datadog's proxy-service pattern for LLM Observability. Changes the exported span shape. See Gateway Mode |
| group_traces_by_session | bool | No | false | Group requests sharing the same x-bf-session-id into one APM trace (agent mode only). See Grouping APM Traces by Session |
| disable_content_logging | bool | No | false | Drop message content from APM spans and LLM Observability payloads. See Controlling Exported Content |
| excluded_attributes | string[] | No | — | Span attribute names to leave out of exported spans. See Excluding Attributes |
| request_headers | string[] | No | - | Request-header name patterns to capture and attach to spans. Supports exact names and wildcards (x-custom-*, *) |
| metric_dimensions | string[] | No | - | x-bf-dim-* dimension names to add as metric tags. See Dimensions in Metrics |
| agentless | bool | No | false | Use agentless mode (direct API) |
| api_key | string | Agentless only | - | Datadog API key (supports env.VAR_NAME) |
| site | string | No | datadoghq.com | Datadog site/region |
