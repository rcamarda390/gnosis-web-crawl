---
title: "OpenTelemetry (OTel): Caller-Supplied Headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Caller-Supplied Headers."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-9.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-11.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Caller-Supplied Headers.

## Caller-Supplied Headers

Headers Bifrost forwards to the upstream provider — both x-bf-eh-* prefixed headers and headers matched by the [direct allowlist](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) — are also surfaced on the llm.call span as gen_ai.request.extra_header.<name> attributes. This makes it easy to filter or correlate traces by caller context (session ID, tenant ID, correlation IDs) without standing up extra plumbing.

For example, sending x-bf-eh-session-id: sess-abc-123 produces the span attribute gen_ai.request.extra_header.session-id = "sess-abc-123". See [Extra Headers](https://docs.getbifrost.ai/providers/request-options.md#extra-headers-x-bf-eh) for the full request format.

## Example Span

```json theme={null}
{
  "name": "gen_ai.chat",
  "attributes": {
    "gen_ai.provider.name": "openai",
    "gen_ai.request.model": "gpt-4",
    "gen_ai.request.temperature": 0.7,
    "gen_ai.request.max_tokens": 1000,
    "gen_ai.usage.prompt_tokens": 45,
    "gen_ai.usage.completion_tokens": 128,
    "gen_ai.usage.total_tokens": 173,
    "gen_ai.usage.cost": 0.0052
  }
}
```

Okta Applications page

## Supported Request Types

The OTel plugin captures all Bifrost request types:

* Chat Completion (streaming and non-streaming) → gen_ai.chat
* Text Completion (streaming and non-streaming) → gen_ai.text
* Embeddings → gen_ai.embedding
* Speech Generation (streaming and non-streaming) → gen_ai.speech
* Transcription (streaming and non-streaming) → gen_ai.transcription
* Responses API → gen_ai.responses
* MCP Tool Calls → MCP client spans with mcp.method.name, plus gen_ai.tool.name, network.transport, and governance identity when available, and error.type on error spans

## Protocol Support

### HTTP (OTLP/HTTP)

Uses HTTP/1.1 or HTTP/2 with JSON or Protobuf encoding:

```json theme={null}
{
  "collector_url": "http://localhost:4318/v1/traces",
  "protocol": "http"
}
```

Default port: 4318

### gRPC (OTLP/gRPC)

Uses gRPC with Protobuf encoding for lower latency:

```json theme={null}
{
  "collector_url": "localhost:4317",
  "protocol": "grpc"
}
```

Default port: 4317

## Metrics Push (Cluster Mode)

> [!NOTE]
>
> Multi-node deployments: If you are running multiple Bifrost nodes, use push-based metrics for accurate aggregation. Pull-based /metrics scraping may miss nodes behind a load balancer.

The OTel plugin supports push-based metrics export via OTLP, which is essential for multi-node cluster deployments. Instead of relying on Prometheus scraping each node's /metrics endpoint (which can miss nodes behind a load balancer), all nodes actively push metrics to a central OTEL Collector.

MCP client operations are exported as mcp.client.operation.duration (histogram, seconds) following the OTel MCP semantic conventions, dimensioned by mcp.method.name, gen_ai.tool.name, network.transport, error.type, and the governance dimensions virtual_key_id, virtual_key_name, team_id, team_name, customer_id, customer_name, business_unit_id, business_unit_name, project_id, project_name. This histogram covers all MCP client methods (tools/call, tools/list, ping, initialize) — to measure tool calls only, filter for mcp.method.name="tools/call".
