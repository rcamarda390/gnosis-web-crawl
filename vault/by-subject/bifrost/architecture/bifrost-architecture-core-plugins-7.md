---
title: "Plugins: **Plugin Communication Patterns**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: **Plugin Communication Patterns**."
relates_to: ["bifrost-architecture-core-plugins", "bifrost-architecture-core-plugins-6"]
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: **Plugin Communication Patterns**.

## **Plugin Communication Patterns**

**Plugin-to-Plugin Communication:**

* **Shared Context:** Plugins can store data in request context for downstream plugins
* **Event System:** Plugin can emit events for other plugins to consume
* **Data Passing:** Structured data exchange between related plugins

**Plugin-to-External Service Communication:**

* **HTTP Clients:** Built-in HTTP client pools for external API calls
* **Database Connections:** Connection pooling for database access
* **Message Queues:** Integration with message queue systems
* **Caching Systems:** Redis, Memcached integration for state storage

**Plugin-to-Bifrost Communication:**

Bifrost exposes internal services to plugins as methods on the request context, so a plugin never has to be handed a service handle at construction time. The context carries a small interface handle; the implementation stays in Bifrost.

* **Model catalog:** `ctx.GetModelInfo(provider, model)` returns pricing, context window and capability metadata; `ctx.CalculateCost(resp)` prices a completed response with governance overrides applied
* **Tracing:** `ctx.SetTraceAttribute(key, value)` and the stream-control methods delegate to the active tracer
* **Logging:** `ctx.Log(level, msg)` writes plugin-scoped entries collected per request

Because these handles live on the request context rather than in plugin constructors, they reach plugins compiled as standalone `.so` binaries with no Bifrost framework dependency. Every accessor is inert - returning a zero value rather than panicking - when the backing service is not configured, which keeps a plugin portable between the HTTP gateway and Go SDK embeddings.

> **📖 Integration Examples:** [Plugin Development Guide →](../../plugins/writing-go-plugin)

***

## Related Architecture Documentation

* **[Request Flow](./request-flow)** - Plugin execution in request processing pipeline
* **[Concurrency Model](./concurrency)** - Plugin concurrency and threading considerations
* **[Benchmarks](../../benchmarking/getting-started)** - Plugin performance characteristics and optimization
* **[MCP System](./mcp)** - Integration between plugins and MCP system

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
