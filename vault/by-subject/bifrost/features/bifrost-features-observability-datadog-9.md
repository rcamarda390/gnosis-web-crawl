---
title: "Datadog: When to Use"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Datadog: When to Use."
relates_to: ["bifrost-features-observability-datadog", "bifrost-features-observability-datadog-8"]
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Datadog: When to Use.

## When to Use

### Datadog Plugin

Choose the Datadog plugin when you:

* Use Datadog as your primary observability platform
* Want native LLM Observability integration with ML App grouping
* Need seamless correlation with existing Datadog APM traces via W3C distributed tracing
* Require Datadog-specific features like notebooks and dashboards
* Want session tracking for conversation flows

### vs. OTel Plugin

Use the [OTel plugin](/features/observability/otel) when you:

* Need multi-vendor observability (send to multiple backends)
* Are using Datadog via an OpenTelemetry Collector
* Want vendor flexibility to switch backends without code changes
* Prefer standardized OpenTelemetry semantic conventions

<Note>
  You can use both plugins simultaneously if needed. The Datadog plugin provides native integration while OTel can send to additional backends.
</Note>

### vs. Built-in Observability

Use [Built-in Observability](/features/observability/default) for:

* Local development and testing
* Simple self-hosted deployments
* No external dependencies required
* Direct database access to logs

***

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

2. Ensure the `site` matches your API key's region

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

1. LLM Observability requires `enable_llm_obs: true` (default)
2. Verify your Datadog plan includes LLM Observability
3. Check the ML App name in Datadog under **LLM Observability** → **Applications**

***

## Next Steps

* **[OTel Plugin](/features/observability/otel)** - OpenTelemetry integration for multi-vendor observability
* **[Built-in Observability](/features/observability/default)** - Local logging for development
* **[Telemetry](/features/telemetry)** - Prometheus metrics and dashboards

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
