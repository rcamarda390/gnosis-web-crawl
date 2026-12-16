---
title: "Bifrost AI Gateway"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost AI Gateway."
relates_to:
  - by-subject/bifrost/general/bifrost-overview-2.md
---

# Bifrost AI Gateway

> Source: https://docs.getbifrost.ai/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost AI Gateway.

> The fastest way to build AI applications that never go down. A high-performance AI gateway unifying 20+ providers through a single OpenAI-compatible API.

Bifrost is a high-performance AI gateway that unifies access to 20+ providers OpenAI, Anthropic, AWS Bedrock, Google Vertex, Azure, and more, through a unified API. Deploy in seconds with zero configuration and get automatic failover, load balancing, semantic caching, and enterprise-grade governance. In sustained benchmarks at 5,000 requests per second, Bifrost adds only 11 µs of overhead per request.

Bifrost architecture diagram

## Get started

> [card] [Gateway setup](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md)
>
> Deploy the HTTP API gateway with a built-in web UI for visual configuration and real-time monitoring

> [card] [Go SDK](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-setting-up.md)
>
> Integrate directly into your Go application for maximum performance and control

## Open source features

> [card] [Drop-in Replacement](by-subject/bifrost/features/bifrost-features-drop-in-replacement.md)
>
> Replace existing AI SDK connections by changing just the base URL. Keep your code, gain fallbacks and governance.

> [card] [Automatic Fallbacks](by-subject/bifrost/features/bifrost-features-fallbacks.md)
>
> Seamless failover between providers and models. When your primary provider fails, Bifrost switches to backups automatically.

> [card] [Load Balancing](by-subject/bifrost/features/bifrost-features-keys-management.md)
>
> Intelligent API key distribution with weighted load balancing, model-specific filtering, and automatic failover.

> [card] [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
>
> The primary governance entity. Control access permissions, budgets, rate limits, and routing per consumer.

> [card] [Routing](by-subject/bifrost/features/bifrost-features-governance-routing.md)
>
> Direct requests to specific models, providers, and keys. Implement weighted strategies and automatic fallbacks.

> [card] [Budget & Rate Limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md)
>
> Hierarchical cost control with budgets and rate limits at virtual key, team, and customer levels.

> [card] [MCP Tool Filtering](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md)
>
> Control which MCP tools are available per virtual key with strict allow-lists.

> [card] [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md)
>
> Intelligent response caching based on semantic similarity. Reduce costs and latency for similar queries.

> [card] [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md)
>
> Monitor every AI request in real-time. Track performance, debug issues, and analyze usage patterns.

> [card] [Prometheus Metrics](by-subject/bifrost/features/bifrost-features-observability-prometheus.md)
>
> Native Prometheus metrics via scraping or Push Gateway for monitoring and alerting.

## Open source features (cont. 1)

> [card] [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md)
>
> OTLP integration for distributed tracing with Grafana, New Relic, Honeycomb, and more.

> [card] [Telemetry](by-subject/bifrost/features/bifrost-features-telemetry.md)
>
> Built-in Prometheus-based monitoring tracking HTTP-level and upstream provider metrics.

> [card] [Custom Plugins](by-subject/bifrost/plugins/bifrost-plugins-getting-started.md)
>
> Extensible middleware architecture. Build Go or WASM plugins for custom logic.

> [card] [Mocker Plugin](by-subject/bifrost/features/bifrost-features-plugins-mocker.md)
>
> Mock AI provider responses for testing, development, and simulation.
