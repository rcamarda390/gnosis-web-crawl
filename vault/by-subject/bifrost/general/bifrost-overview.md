---
title: "Bifrost AI Gateway"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost AI Gateway."
relates_to: ["bifrost-overview-2"]
---

# Bifrost AI Gateway

> Source: https://docs.getbifrost.ai/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost AI Gateway.

> The fastest way to build AI applications that never go down. A high-performance AI gateway unifying 20+ providers through a single OpenAI-compatible API.

Bifrost is a high-performance AI gateway that unifies access to 20+ providers OpenAI, Anthropic, AWS Bedrock, Google Vertex, Azure, and more, through a unified API. Deploy in seconds with zero configuration and get automatic failover, load balancing, semantic caching, and enterprise-grade governance. In sustained benchmarks at 5,000 requests per second, Bifrost adds only **11 µs** of overhead per request.

<Frame>
  <img src="https://mintcdn.com/bifrost/NHr1AFY53gy46fQt/media/architecture.png?fit=max&auto=format&n=NHr1AFY53gy46fQt&q=85&s=2cf4d17eddbb8539ee74dfd908c76cbb" alt="Bifrost architecture diagram" width="100%" data-path="media/architecture.png" />
</Frame>

## Get started

<CardGroup cols={2}>
  <Card title="Gateway setup" icon="server" href="/quickstart/gateway/setting-up">
    Deploy the HTTP API gateway with a built-in web UI for visual configuration and real-time monitoring
  </Card>

  <Card title="Go SDK" icon="code" href="/quickstart/go-sdk/setting-up">
    Integrate directly into your Go application for maximum performance and control
  </Card>
</CardGroup>

***

## Open source features

<CardGroup cols={2}>
  <Card title="Drop-in Replacement" icon="shuffle" href="/features/drop-in-replacement">
    Replace existing AI SDK connections by changing just the base URL. Keep your code, gain fallbacks and governance.
  </Card>

  <Card title="Automatic Fallbacks" icon="list-check" href="/features/fallbacks">
    Seamless failover between providers and models. When your primary provider fails, Bifrost switches to backups automatically.
  </Card>

  <Card title="Load Balancing" icon="scale-balanced" href="/features/keys-management">
    Intelligent API key distribution with weighted load balancing, model-specific filtering, and automatic failover.
  </Card>

  <Card title="Virtual Keys" icon="key" href="/features/governance/virtual-keys">
    The primary governance entity. Control access permissions, budgets, rate limits, and routing per consumer.
  </Card>

  <Card title="Routing" icon="arrow-progress" href="/features/governance/routing">
    Direct requests to specific models, providers, and keys. Implement weighted strategies and automatic fallbacks.
  </Card>

  <Card title="Budget & Rate Limits" icon="money-bills" href="/features/governance/budget-and-limits">
    Hierarchical cost control with budgets and rate limits at virtual key, team, and customer levels.
  </Card>

  <Card title="MCP Tool Filtering" icon="grid-2" href="/features/governance/mcp-tools">
    Control which MCP tools are available per virtual key with strict allow-lists.
  </Card>

  <Card title="Semantic Caching" icon="database" href="/features/semantic-caching">
    Intelligent response caching based on semantic similarity. Reduce costs and latency for similar queries.
  </Card>

  <Card title="Built-in Observability" icon="cube" href="/features/observability/default">
    Monitor every AI request in real-time. Track performance, debug issues, and analyze usage patterns.
  </Card>

## Open source features (cont. 1)

  <Card title="Prometheus Metrics" icon="chart-line" href="/features/observability/prometheus">
    Native Prometheus metrics via scraping or Push Gateway for monitoring and alerting.
  </Card>

  <Card title="OpenTelemetry" icon="bolt" href="/features/observability/otel">
    OTLP integration for distributed tracing with Grafana, New Relic, Honeycomb, and more.
  </Card>

  <Card title="Telemetry" icon="gauge" href="/features/telemetry">
    Built-in Prometheus-based monitoring tracking HTTP-level and upstream provider metrics.
  </Card>

  <Card title="Custom Plugins" icon="puzzle-piece" href="/plugins/getting-started">
    Extensible middleware architecture. Build Go or WASM plugins for custom logic.
  </Card>

  <Card title="Mocker Plugin" icon="mask" href="/features/plugins/mocker">
    Mock AI provider responses for testing, development, and simulation.
  </Card>
</CardGroup>

***
