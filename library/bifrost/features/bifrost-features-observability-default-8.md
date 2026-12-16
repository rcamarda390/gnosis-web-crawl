---
title: "Built-in Observability: When to Use"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: When to Use."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-7.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: When to Use.

## When to Use

### Built-in Observability

Use the built-in logging plugin for:

* Local Development: Quick setup with SQLite, no external dependencies
* Self-hosted Deployments: Full control over your data with PostgreSQL
* Simple Use Cases: Basic monitoring and debugging needs
* Privacy-sensitive Workloads: Keep all logs on your infrastructure

### vs. Maxim Plugin

Switch to the [Maxim plugin](by-subject/bifrost/features/bifrost-features-observability-maxim.md) for:

* Advanced evaluation and testing workflows
* Prompt engineering and experimentation
* Multi-team governance and collaboration
* Production monitoring with alerts and SLAs
* Dataset management and annotation pipelines

### vs. OTel Plugin

Switch to the [OTel plugin](by-subject/bifrost/features/bifrost-features-observability-otel.md) for:

* Integration with existing observability infrastructure
* Correlation with application traces and metrics
* Custom collector configurations
* Compliance and enterprise requirements

## Performance

The logging plugin is designed for zero-impact observability:

* Async Operations: All database writes happen in background goroutines
* Sync.Pool: Reuses memory allocations for LogMessage and UpdateLogData structs
* Batch Processing: Efficiently handles high request volumes
* Automatic Cleanup: Removes stale processing logs every 30 seconds

In benchmarks, the logging plugin adds \< 0.1ms overhead to request processing time.

## Connectors

> [card] [Maxim AI](by-subject/bifrost/features/bifrost-features-observability-maxim.md)
>
> Comprehensive LLM observability and evaluation.

> [card] [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md)
>
> OTLP integration for distributed tracing.

> [card] [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md)
>
> Native Prometheus metrics.

> [card] [Datadog](by-subject/bifrost/features/bifrost-features-observability-datadog.md)
>
> Native APM, LLM Observability, and metrics.

## Next Steps

* [Gateway Setup](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) - Get Bifrost running with tracing enabled
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure multiple providers for better insights
* [Telemetry](by-subject/bifrost/features/bifrost-features-telemetry.md) - Prometheus metrics and dashboards
* [Governance](https://docs.getbifrost.ai/features/governance) - Virtual keys and usage limits
