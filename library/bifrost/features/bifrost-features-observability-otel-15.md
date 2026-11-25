---
title: "OpenTelemetry (OTel): When to Use"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): When to Use."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-14.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): When to Use.

## When to Use

### OTel Plugin

Choose the OTel plugin when you:

* Have existing OpenTelemetry infrastructure
* Need to correlate LLM traces with application traces
* Require compliance with enterprise observability standards
* Want vendor flexibility (switch backends without code changes)
* Need multi-service distributed tracing

### vs. Built-in Observability

Use [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for:

* Local development and testing
* Simple self-hosted deployments
* No external dependencies
* Direct database access to logs

### vs. Maxim Plugin

Use the [Maxim Plugin](by-subject/bifrost/features/bifrost-features-observability-maxim.md) for:

* Advanced LLM evaluation and testing
* Prompt engineering and experimentation
* Team collaboration and governance
* Production monitoring with alerts
* Dataset management and curation

## Agent Gateway

Agent Gateway operations are exported through the same OTel profiles as LLM and MCP calls. Each A2A operation becomes a client span with bifrost.a2a.operation.name, the agent name, status, timing, and available task and conversation IDs. Protocol methods also carry a2a.method.name; gateway-owned operations such as push_delivery use the Bifrost operation name. Streaming status and artifact updates appear as span events.

Structured request and response content uses gen_ai.input.messages and gen_ai.output.messages. Returned tasks, artifacts, and accumulated streaming output are represented in that content. Profile-level disable_content_logging, virtual-key or project content suppression, disable_root_span_content, and excluded_attributes apply to A2A exports too. Disabling content leaves operation metadata available.

Raw HTTP bodies require both Agent Gateway raw capture and the profile's export_raw_payloads. Enabling capture alone does not export raw bodies. gRPC operations retain structured content but do not have raw HTTP capture.

When metrics are enabled, a2a.client.operation.duration records one duration in seconds per operation. Dimensions include bifrost.a2a.operation.name, the available method and upstream transport, governance attribution, and error.type on failures. Task, message, and session IDs are not metric dimensions.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### Connection Issues

Verify collector is reachable:

```bash theme={null}
# Test HTTP endpoint
curl -v http://localhost:4318/v1/traces

# Test gRPC endpoint (requires grpcurl)
grpcurl -plaintext localhost:4317 list
```

### Missing Traces

Check Bifrost logs for emission errors:

```bash theme={null}
# Enable debug logging
bifrost-http --log-level debug
```

### Authentication Failures

Verify environment variables are set:

```bash theme={null}
echo $OTEL_API_KEY
```

## Next Steps

* [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Local logging for development
* [Maxim Plugin](by-subject/bifrost/features/bifrost-features-observability-maxim.md) - Advanced LLM evaluation and monitoring
* [Telemetry](https://docs.getbifrost.ai/features/telemetry.md) - Prometheus metrics and dashboards
