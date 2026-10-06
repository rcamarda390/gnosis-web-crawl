---
title: "Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 4)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 4)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-4", "bifrost-plugins-writing-go-plugin-6"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 4).

## Step 2: Implement the Plugin Interface (cont. 4)

  </Tab>

## Step 2: Implement the Plugin Interface (cont. 5)

  <Tab title="v1.3.x">
    ```go theme={null}
    package main

    import (
    	"fmt"

    	"github.com/maximhq/bifrost/core/schemas"
    )

    // Init is called when the plugin is loaded
    // config contains the plugin configuration from config.json
    func Init(config any) error {
    	fmt.Println("Init called")
    	// Initialize your plugin here (database connections, API clients, etc.)
    	return nil
    }

    // GetName returns the plugin's unique identifier
    func GetName() string {
    	return "Hello World Plugin"
    }

    // TransportInterceptor modifies raw HTTP headers and body
    // Only called when using HTTP transport (bifrost-http)
    func TransportInterceptor(ctx *schemas.BifrostContext, url string, headers map[string]string, body map[string]any) (map[string]string, map[string]any, error) {
    	fmt.Println("TransportInterceptor called")
    	// Modify headers or body before they enter Bifrost core
    	return headers, body, nil
    }

    // PreHook is called before the request is sent to the provider
    // This is where you can modify requests or short-circuit the flow
    func PreHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.PluginShortCircuit, error) {
    	fmt.Println("PreHook called")
    	// Modify the request or return a short-circuit to skip provider call
    	return req, nil, nil
    }

    // PostHook is called after receiving a response from the provider
    // This is where you can modify responses or handle errors
    func PostHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
    	fmt.Println("PostHook called")
    	// Modify the response or error before returning to caller
    	return resp, bifrostErr, nil
    }

    // Cleanup is called when Bifrost shuts down
    func Cleanup() error {
    	fmt.Println("Cleanup called")
    	// Clean up resources (close connections, flush buffers, etc.)
    	return nil
    }
    ```

## Step 2: Implement the Plugin Interface (cont. 6)

  </Tab>
</Tabs>

## Understanding Each Function

#### `Init(config any) error`

Called once when the plugin is loaded. Use this to:

* Parse plugin configuration
* Initialize database connections
* Set up API clients
* Validate required environment variables

```go theme={null}
func Init(config any) error {
	// Parse configuration
	cfg, ok := config.(map[string]interface{})
	if !ok {
		return fmt.Errorf("invalid config format")
	}

	apiKey := cfg["api_key"].(string)
	// Initialize your resources
	return nil
}
```

#### `GetName() string`

Returns a unique identifier for your plugin. This name appears in logs and status reports.

#### `ctx.Log(level, msg)` <sup>v1.5.x+</sup>

Emits a structured log entry scoped to the current plugin. Use this instead of `fmt.Println` for production logging - entries are collected per-request and can be retrieved programmatically.

```go theme={null}
ctx.Log(schemas.LogLevelInfo, "processing request")
ctx.Log(schemas.LogLevelWarn, "cache miss, falling back to provider")
ctx.Log(schemas.LogLevelError, "failed to parse response body")
```

**Available log levels:**

| Constant | Value |
| - | - |
| `schemas.LogLevelDebug` | `"debug"` |
| `schemas.LogLevelInfo` | `"info"` |
| `schemas.LogLevelWarn` | `"warn"` |
| `schemas.LogLevelError` | `"error"` |

Key points:

* **Thread-safe** - safe to call from concurrent goroutines
* **Scoped** - each entry is automatically tagged with your plugin's name
* **Timestamped** - entries include Unix millisecond timestamps
* **No-op when unscoped** - safe to call in any context; silently ignored outside plugin hooks
* Logs are retrievable via `ctx.GetPluginLogs()` (read copy) or `ctx.DrainPluginLogs()` (transfer ownership)

#### `ctx.GetModelInfo(provider, model)` <sup>v1.6.7+</sup>

Returns pricing and capability metadata for a model - the same information the `/v1/models` endpoint reports. Available from every hook, and from plugins built without a `framework` dependency.
