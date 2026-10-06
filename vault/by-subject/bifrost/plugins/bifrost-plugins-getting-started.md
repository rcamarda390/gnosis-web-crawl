---
title: "Getting Started"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Getting Started."
relates_to: ["bifrost-plugins-getting-started-2"]
---

# Getting Started

> Source: https://docs.getbifrost.ai/plugins/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Getting Started.

> Learn how to extend Bifrost's functionality by creating custom plugins that intercept and modify requests and responses.

<Note>
  Dynamic plugins require dynamic builds of Bifrost which are not enabled by default to keep Bifrost setup easier. If you want to build and try custom plugins on OSS read [building dynamically linked Bifrost binary](./building-dynamic-binary)
</Note>

## What are Bifrost Plugins?

Bifrost plugins allow you to extend the gateway's functionality by intercepting requests and responses. Plugins can modify, log, validate, or enrich data as it flows through the system, giving you powerful hooks into Bifrost's request lifecycle.

## Use Cases

Custom plugins enable you to:

* **Transform requests and responses** - Modify data before it reaches providers or after it returns
* **Add custom validation** - Enforce business rules on incoming requests
* **Implement custom caching** - Cache responses based on custom logic
* **Integrate with external systems** - Send data to logging, monitoring, or analytics platforms
* **Apply custom transformations** - Parse, filter, or enrich LLM responses

## Plugin Architecture

<img src="https://mintcdn.com/bifrost/CzrSKWBKyCKO7kuB/media/dynamic-plugins-architecture.png?fit=max&auto=format&n=CzrSKWBKyCKO7kuB&q=85&s=93a72f8781c8910d6b281f6a5a403839" alt="architecture" width="2007" height="936" data-path="media/dynamic-plugins-architecture.png" />

Bifrost leverages **Go's native plugin system** to enable dynamic extensibility. Plugins are built as **shared object files** (`.so` files) that are loaded at runtime by the Bifrost gateway.

## How Go Plugins Work

Go plugins use the `plugin` package from the standard library, which allows Go programs to dynamically load code at runtime. Here's what makes this approach powerful:

* **Native Go Integration** - Plugins are written in Go and have full access to Bifrost's type system and interfaces
* **Dynamic Loading** - Plugins can be loaded, unloaded, and reloaded without restarting Bifrost
* **Type Safety** - Go's type system ensures plugin methods match expected signatures
* **Performance** - No IPC overhead; plugins run in the same process as Bifrost

## Building Shared Objects

Plugins must be compiled as shared objects using Go's `-buildmode=plugin` flag:

```bash theme={null}
go build -buildmode=plugin -o myplugin.so main.go
```

This generates a `.so` file that exports specific functions matching Bifrost's plugin interface:

<Tabs>
  <Tab title="v1.4.x+">
    * `Init(config any) error` - Initialize the plugin with configuration
    * `GetName() string` - Return the plugin name
    * `HTTPTransportPreAuthHook()` <sup>v2.0+</sup> - Intercept HTTP requests before the transport authenticates them; the seam for supplying credentials (HTTP transport only)
    * `HTTPTransportPreHook()` - Intercept HTTP requests after authentication, before they enter Bifrost core (HTTP transport only)
    * `HTTPTransportPostHook()` - Intercept HTTP responses after they exit Bifrost core (HTTP transport only)
    * `PreRequestHook()` <sup>v1.6.x+</sup> - Once-per-request routing phase: decide provider/model/fallbacks
    * `PreLLMHook()` - Intercept requests before they reach providers (runs per provider attempt)
    * `PostLLMHook()` - Process responses after provider calls (runs per provider attempt)
    * `Cleanup() error` - Clean up resources on shutdown
  </Tab>

  <Tab title="v1.3.x">
    * `Init(config any) error` - Initialize the plugin with configuration
    * `GetName() string` - Return the plugin name
    * `TransportInterceptor()` - Modify raw HTTP headers/body (HTTP transport only)
    * `PreLLMHook()` - Intercept requests before they reach providers
    * `PostLLMHook()` - Process responses after provider calls
    * `Cleanup() error` - Clean up resources on shutdown
  </Tab>
</Tabs>
