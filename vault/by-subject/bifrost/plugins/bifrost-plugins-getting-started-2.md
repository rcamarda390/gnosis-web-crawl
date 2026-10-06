---
title: "Getting Started: Platform Requirements"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Getting Started: Platform Requirements."
relates_to: ["bifrost-plugins-getting-started"]
---

# Getting Started

> Source: https://docs.getbifrost.ai/plugins/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Getting Started: Platform Requirements.

## Platform Requirements

**Important Limitations:**

* **Supported Platforms**: Linux and macOS (Darwin) only
* **No Cross-Compilation**: Plugins must be built on the target platform
* **Architecture Matching**: Plugin and Bifrost must use the same architecture (amd64, arm64)
* **Go Version Compatibility**: Plugin must be built with the same Go version as Bifrost

This means if you're running Bifrost on Linux AMD64, you must build your plugin on Linux AMD64 with the same Go version.

## Plugin Lifecycle

1. **Load** - Bifrost loads the `.so` file using Go's `plugin.Open()`
2. **Initialize** - Calls `Init()` with configuration from `config.json`
3. **Hook Execution** - Calls `PreRequestHook()`, `PreLLMHook()` and `PostLLMHook()` for each request
4. **Cleanup** - Calls `Cleanup()` when Bifrost shuts down

Plugins execute in a specific order:

<Tabs>
  <Tab title="v1.4.x+">
    1. `HTTPTransportPreAuthHook` <sup>v2.0+</sup> - Intercept HTTP requests before authentication (HTTP transport only)
    2. `HTTPTransportPreHook` - Intercept HTTP requests after authentication (HTTP transport only)
    3. `PreRequestHook` <sup>v1.6.x+</sup> - **Once per request**, before any provider call. Routing decisions (provider/model/fallbacks) happen here and propagate to every attempt.
    4. `PreLLMHook`/`PreMCPHook` - Per provider attempt, registration order, can short-circuit requests
    5. Provider call (if not short-circuited)
    6. `PostLLMHook`/`PostMCPHook` - Per provider attempt, reverse order of PreHooks
    7. `HTTPTransportPostHook` - Intercept HTTP responses (HTTP transport only, reverse order)
  </Tab>

  <Tab title="v1.3.x">
    1. `TransportInterceptor` - Modifies raw HTTP requests (HTTP transport only)
    2. `PreHook` - Executes in registration order, can short-circuit requests
    3. Provider call (if not short-circuited)
    4. `PostHook` - Executes in reverse order of PreHooks
  </Tab>
</Tabs>

## Next Steps

Ready to build your first plugin? Choose your approach:

* **[Writing Go Plugins](./writing-go-plugin)** - Native Go plugins using shared objects (`.so` files). Best for performance and full Go ecosystem access.
* **[Writing WASM Plugins (Deprecated)](./writing-wasm-plugin)** - Legacy WebAssembly plugin guide for existing deployments. Use Go plugins for new development while webhook-based plugins are being added.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
