---
title: "Plugins: Common Integration Scenarios"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Common Integration Scenarios."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-5.md
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Common Integration Scenarios.

## Common Integration Scenarios

1. Authentication & Authorization

* Pre-processing Hook: Validate API keys or JWT tokens
* Configuration: External identity provider integration
* Error Handling: Return 401/403 responses for invalid credentials
* Performance: Sub-5μs validation with caching

2. Rate Limiting & Quotas

* Pre-processing Hook: Check request quotas and limits
* Storage: Redis or in-memory rate limit tracking
* Algorithms: Token bucket, sliding window, fixed window
* Responses: 429 Too Many Requests with retry headers

3. Request/Response Transformation

* Dual Hooks: Pre-processing for requests, post-processing for responses
* Use Cases: Data format conversion, field mapping, content filtering
* Performance: Streaming transformations for large payloads
* Compatibility: Provider-specific format adaptations

4. Monitoring & Analytics

* Post-processing Hook: Collect metrics and logs after request completion
* Destinations: Prometheus, DataDog, custom analytics systems
* Data: Request/response metadata, performance metrics, error tracking
* Privacy: Configurable data sanitization and filtering

## Plugin Communication Patterns

Plugin-to-Plugin Communication:

* Shared Context: Plugins can store data in request context for downstream plugins
* Event System: Plugin can emit events for other plugins to consume
* Data Passing: Structured data exchange between related plugins

Plugin-to-External Service Communication:

* HTTP Clients: Built-in HTTP client pools for external API calls
* Database Connections: Connection pooling for database access
* Message Queues: Integration with message queue systems
* Caching Systems: Redis, Memcached integration for state storage

Plugin-to-Bifrost Communication:

Bifrost exposes internal services to plugins as methods on the request context, so a plugin never has to be handed a service handle at construction time. The context carries a small interface handle; the implementation stays in Bifrost.

* Model catalog: ctx.GetModelInfo(provider, model) returns pricing, context window and capability metadata; ctx.CalculateCost(resp) prices a completed response with governance overrides applied; ctx.CalculateCostBreakdown(resp) returns that same price split into input, output and additional sides with per-category details (text, cache read, cache write, reasoning, guardrail, and so on)
* Tracing: ctx.SetTraceAttribute(key, value) and the stream-control methods delegate to the active tracer
* Logging: ctx.Log(level, msg) writes plugin-scoped entries collected per request

Because these handles live on the request context rather than in plugin constructors, they reach plugins compiled as standalone .so binaries with no Bifrost framework dependency. Every accessor is inert - returning a zero value rather than panicking - when the backing service is not configured, which keeps a plugin portable between the HTTP gateway and Go SDK embeddings.

> 📖 Integration Examples: [Plugin Development Guide →](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md)

## Related Architecture Documentation

* [Request Flow](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md) - Plugin execution in request processing pipeline
* [Concurrency Model](by-subject/bifrost/architecture/bifrost-architecture-core-concurrency.md) - Plugin concurrency and threading considerations
* [Benchmarks](by-subject/bifrost/benchmarking/bifrost-benchmarking-getting-started.md) - Plugin performance characteristics and optimization
* [MCP System](by-subject/bifrost/architecture/bifrost-architecture-core-mcp.md) - Integration between plugins and MCP system
