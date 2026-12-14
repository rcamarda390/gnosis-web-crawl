---
title: "Getting Started: Plugin Lifecycle"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/getting-started.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Getting Started: Plugin Lifecycle."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-getting-started.md
---

# Getting Started

> Source: https://docs.getbifrost.ai/plugins/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Getting Started: Plugin Lifecycle.

## Plugin Lifecycle

1. Load - Bifrost loads the .so file using Go's plugin.Open()
2. Initialize - Calls Init() with configuration from config.json
3. Hook Execution - Calls PreRequestHook(), PreLLMHook() and PostLLMHook() for each request
4. Cleanup - Calls Cleanup() when Bifrost shuts down

Plugins execute in a specific order:

> [tab] v1.4.x+
>
> 1. HTTPTransportPreAuthHook <sup>v2.0+</sup> - Intercept HTTP requests before authentication (HTTP transport only)
> 2. HTTPTransportPreHook - Intercept HTTP requests after authentication (HTTP transport only)
> 3. PreRequestHook <sup>v1.6.x+</sup> - Once per request, before any provider call. Routing decisions (provider/model/fallbacks) happen here and propagate to every attempt.
> 4. PreLLMHook/PreMCPHook - Per provider attempt, registration order, can short-circuit requests
> 5. Provider call (if not short-circuited)
> 6. PostLLMHook/PostMCPHook - Per provider attempt, reverse order of PreHooks
> 7. HTTPTransportPostHook - Intercept HTTP responses (HTTP transport only, reverse order)
> 8. HTTPTransportResponseHeadersHook - Finalize response headers before they are committed, including for streams (HTTP transport only, reverse order)
> 9. HTTPTransportStreamChunkHook - Intercept each streaming payload chunk (HTTP transport only, reverse order)

> [tab] v1.3.x
>
> 1. TransportInterceptor - Modifies raw HTTP requests (HTTP transport only)
> 2. PreHook - Executes in registration order, can short-circuit requests
> 3. Provider call (if not short-circuited)
> 4. PostHook - Executes in reverse order of PreHooks

## Next Steps

Ready to build your first plugin? Choose your approach:

* [Writing Go Plugins](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md) - Native Go plugins using shared objects (.so files). Best for performance and full Go ecosystem access.
* [Writing WASM Plugins (Deprecated)](by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md) - Legacy WebAssembly plugin guide for existing deployments. Use Go plugins for new development while webhook-based plugins are being added.
