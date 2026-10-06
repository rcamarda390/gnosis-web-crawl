---
title: "OpenTelemetry (OTel): Controlling Exported Content"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Controlling Exported Content."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-8", "bifrost-features-observability-otel-10"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Controlling Exported Content.

## Controlling Exported Content

Two profile-level flags control how much message content leaves Bifrost:

| Flag | Effect |
| - | - |
| `disable_content_logging` | Drops input/output message content, prompt and instructions, model reasoning, tool definitions, and tool call arguments/results from **every** exported span. Metadata is still exported, including model, provider, tokens, cost, latency, status, and governance attribution. |
| `disable_root_span_content` | When used alone, drops content from the **root span only**. Bifrost duplicates input/output onto the root span for trace-level display; this removes that duplication while child spans keep full content. Useful when your backend indexes root-span attributes and you want to limit the blast radius without losing detail. `disable_content_logging` takes precedence: when it is enabled, child spans lose their content too. |

```json theme={null}
{
  "name": "otel",
  "config": {
    "collector_url": "http://localhost:4318",
    "trace_type": "genai_extension",
    "protocol": "http",
    "disable_content_logging": true
  }
}
```

<Warning>
  These flags are **independent** of the global `client.disable_content_logging`, which governs the Bifrost log store only. Setting the client flag does not stop content from being exported to your OTLP collector. Set `disable_content_logging` on the OTel profile as well.

  Values captured via `request_headers` are attached to the root span **regardless** of either flag. Only enable header capture for headers you intend to export.
</Warning>

## Performance Metrics

* Token usage (prompt, completion, total)
* Cost calculations in dollars
* Latency and timing (start/end timestamps)
* Error details with status codes

## Caller-Supplied Headers

Headers Bifrost forwards to the upstream provider — both `x-bf-eh-*` prefixed headers and headers matched by the [direct allowlist](/deployment-guides/config-json/client#header-filtering) — are also surfaced on the `llm.call` span as `gen_ai.request.extra_header.<name>` attributes. This makes it easy to filter or correlate traces by caller context (session ID, tenant ID, correlation IDs) without standing up extra plumbing.

For example, sending `x-bf-eh-session-id: sess-abc-123` produces the span attribute `gen_ai.request.extra_header.session-id = "sess-abc-123"`. See [Extra Headers](/providers/request-options#extra-headers-x-bf-eh) for the full request format.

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

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/grafana-otel-span-details.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=d0d071e7209de2370bb756ef7214ce9d" alt="Okta Applications page" width="2200" height="1216" data-path="media/grafana-otel-span-details.png" />
</Frame>

***

## Supported Request Types

The OTel plugin captures all Bifrost request types:

* **Chat Completion** (streaming and non-streaming) → `gen_ai.chat`
* **Text Completion** (streaming and non-streaming) → `gen_ai.text`
* **Embeddings** → `gen_ai.embedding`
* **Speech Generation** (streaming and non-streaming) → `gen_ai.speech`
* **Transcription** (streaming and non-streaming) → `gen_ai.transcription`
* **Responses API** → `gen_ai.responses`
* **MCP Tool Calls** → MCP client spans with `mcp.method.name`, plus `gen_ai.tool.name`, `network.transport`, and governance identity when available, and `error.type` on error spans

***

## Protocol Support

### HTTP (OTLP/HTTP)

Uses HTTP/1.1 or HTTP/2 with JSON or Protobuf encoding:

```json theme={null}
{
  "collector_url": "http://localhost:4318/v1/traces",
  "protocol": "http"
}
```

Default port: **4318**

### gRPC (OTLP/gRPC)

Uses gRPC with Protobuf encoding for lower latency:

```json theme={null}
{
  "collector_url": "localhost:4317",
  "protocol": "grpc"
}
```

Default port: **4317**

***
