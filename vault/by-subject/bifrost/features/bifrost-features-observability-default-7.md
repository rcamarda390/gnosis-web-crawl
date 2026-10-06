---
title: "Built-in Observability: When to Use"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability: When to Use."
relates_to: ["bifrost-features-observability-default", "bifrost-features-observability-default-6"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability: When to Use.

## When to Use

### Built-in Observability

Use the built-in logging plugin for:

* **Local Development**: Quick setup with SQLite, no external dependencies
* **Self-hosted Deployments**: Full control over your data with PostgreSQL
* **Simple Use Cases**: Basic monitoring and debugging needs
* **Privacy-sensitive Workloads**: Keep all logs on your infrastructure

### vs. Maxim Plugin

Switch to the [Maxim plugin](./maxim) for:

* Advanced evaluation and testing workflows
* Prompt engineering and experimentation
* Multi-team governance and collaboration
* Production monitoring with alerts and SLAs
* Dataset management and annotation pipelines

### vs. OTel Plugin

Switch to the [OTel plugin](./otel) for:

* Integration with existing observability infrastructure
* Correlation with application traces and metrics
* Custom collector configurations
* Compliance and enterprise requirements

***

## Performance

The logging plugin is designed for **zero-impact observability**:

* **Async Operations**: All database writes happen in background goroutines
* **Sync.Pool**: Reuses memory allocations for LogMessage and UpdateLogData structs
* **Batch Processing**: Efficiently handles high request volumes
* **Automatic Cleanup**: Removes stale processing logs every 30 seconds

In benchmarks, the logging plugin adds **\< 0.1ms overhead** to request processing time.

***

## Connectors

<CardGroup cols={2}>
  <Card title="Maxim AI" icon="infinity" href="/features/observability/maxim">
    Comprehensive LLM observability and evaluation.
  </Card>

  <Card title="OpenTelemetry" icon="bolt" href="/features/observability/otel">
    OTLP integration for distributed tracing.
  </Card>

  <Card title="Prometheus" icon="chart-line" href="/features/observability/prometheus">
    Native Prometheus metrics.
  </Card>

  <Card title="Datadog" icon="dog" href="/features/observability/datadog">
    Native APM, LLM Observability, and metrics.
  </Card>
</CardGroup>

***

## Next Steps

* **[Gateway Setup](../../quickstart/gateway/setting-up)** - Get Bifrost running with tracing enabled
* **[Provider Configuration](../../quickstart/gateway/provider-configuration)** - Configure multiple providers for better insights
* **[Telemetry](../telemetry)** - Prometheus metrics and dashboards
* **[Governance](../governance)** - Virtual keys and usage limits

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
