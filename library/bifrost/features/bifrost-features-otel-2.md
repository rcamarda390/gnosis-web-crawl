---
title: "OpenTelemetry: Setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/otel.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenTelemetry: Setup."
relates_to:
  - by-subject/bifrost/features/bifrost-features-otel.md
---

# OpenTelemetry

> Source: https://docs.getbifrost.ai/features/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenTelemetry: Setup.

## Setup

OpenTelemetry export is configured through the Bifrost UI, config.json, or the Go SDK. Full configuration options, popular platform recipes (Grafana Cloud, Datadog, New Relic, Honeycomb, Langfuse, self-hosted), cluster-mode metrics push, and the local Docker Compose stack are documented on the integrations page:

> [card] [OpenTelemetry Integration Guide](by-subject/bifrost/features/bifrost-features-observability-otel.md)
>
> Full configuration reference, platform-specific examples, Docker Compose stack, and metrics push setup.

## Next Steps

* [OpenTelemetry Integration](by-subject/bifrost/features/bifrost-features-observability-otel.md) — Full setup with platform-specific examples
* [Telemetry](by-subject/bifrost/features/bifrost-features-telemetry.md) — Prometheus metrics that complement OTel traces
* [Extra Headers Reference](by-subject/bifrost/providers/bifrost-providers-request-options.md) — Full x-bf-eh-* request format
