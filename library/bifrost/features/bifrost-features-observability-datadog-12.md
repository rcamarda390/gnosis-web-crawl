---
title: "Datadog: Agent Gateway"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Agent Gateway."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-11.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Agent Gateway.

## Agent Gateway

A2A operations are exported as APM spans through the configured agent or agentless mode. When enable_llm_obs is enabled, they also appear as agent spans in LLM Observability. The existing service, environment, ML app, session, and tracing configuration applies.

Spans carry the operation name, agent, status, timing, and available task, conversation, transport, and governance attributes. Structured input and output include messages, returned tasks, artifacts, and accumulated streaming output. Streaming updates are available as span events or event metadata. disable_content_logging, virtual-key or project content suppression, and excluded_attributes apply before export. Raw HTTP capture is not exported by this connector.

bifrost.a2a.client.operation.duration records operation duration in seconds. Its dimensions are operation, the available method and upstream_transport, governance attribution, and error_type on failures. Failed and rejected tasks retain their error classification; push callback failures and retries are recorded as separate delivery attempts. Task and session IDs remain span attributes rather than metric tags.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### Agent Connectivity Issues

Verify the Datadog Agent is running and accessible:

```bash theme={null}
# Check agent status
datadog-agent status

# Test APM endpoint
curl -v http://localhost:8126/info

# Test DogStatsD (should accept UDP packets)
echo "test.metric:1|c" | nc -u -w1 localhost 8125
```

### Agentless Mode Not Working

1. Verify your API key is valid:

```bash theme={null}
curl -X GET "https://api.datadoghq.com/api/v1/validate" \
  -H "DD-API-KEY: $DD_API_KEY"
```

2. Ensure the site matches your API key's region

3. Check that the API key environment variable is set:

```bash theme={null}
echo $DD_API_KEY
```

### Missing Traces

1. Enable debug logging in Bifrost:

```bash theme={null}
bifrost-http --log-level debug
```

2. Verify traces are enabled in your configuration:

```json theme={null}
{
  "enable_traces": true,
  "enable_llm_obs": true
}
```

3. Check for errors in the Bifrost logs related to the Datadog plugin

### Missing Metrics

1. Verify DogStatsD is running (agent mode):

```bash theme={null}
datadog-agent status | grep DogStatsD
```

2. Ensure metrics are enabled:

```json theme={null}
{
  "enable_metrics": true
}
```

3. For agentless mode, verify your API key has metrics submission permissions

### LLM Observability Not Appearing

1. LLM Observability requires enable_llm_obs: true (default)
2. Verify your Datadog plan includes LLM Observability
3. Check the ML App name in Datadog under LLM Observability → Applications

## Next Steps

* [OTel Plugin](by-subject/bifrost/features/bifrost-features-observability-otel.md) - OpenTelemetry integration for multi-vendor observability
* [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Local logging for development
* [Telemetry](https://docs.getbifrost.ai/features/telemetry.md) - Prometheus metrics and dashboards
