---
title: "OpenTelemetry: Setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry: Setup."
relates_to: ["bifrost-features-otel"]
---

# OpenTelemetry

> Source: https://docs.getbifrost.ai/features/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry: Setup.

## Setup

OpenTelemetry export is configured through the Bifrost UI, `config.json`, or the Go SDK. Full configuration options, popular platform recipes (Grafana Cloud, Datadog, New Relic, Honeycomb, Langfuse, self-hosted), cluster-mode metrics push, and the local Docker Compose stack are documented on the integrations page:

<Card title="OpenTelemetry Integration Guide" icon="bolt" href="/features/observability/otel">
  Full configuration reference, platform-specific examples, Docker Compose stack, and metrics push setup.
</Card>

***

## Next Steps

* **[OpenTelemetry Integration](./observability/otel)** — Full setup with platform-specific examples
* **[Telemetry](./telemetry)** — Prometheus metrics that complement OTel traces
* **[Extra Headers Reference](/providers/request-options#extra-headers-x-bf-eh)** — Full `x-bf-eh-*` request format

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
