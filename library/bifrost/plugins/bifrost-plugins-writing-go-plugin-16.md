---
title: "Writing Go Plugins: Step 6: Test Your Plugin"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Step 6: Test Your Plugin."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-15.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-17.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Step 6: Test Your Plugin.

## Step 6: Test Your Plugin

Start Bifrost and verify your plugin loads:

```bash theme={null}
./bifrost-http
```

You should see output like:

```
Init called
[INFO] Plugin loaded: Hello World Plugin
```

Make a test request:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Check the logs for plugin hook calls:

> [tab] v1.5.x+ (non-streaming)
>
> ```
> HTTPTransportPreHook called
> PreLLMHook called
> PostLLMHook called
> HTTPTransportPostHook called
> ```

> [tab] v1.5.x+ (streaming)
>
> ```
> HTTPTransportPreHook called
> PreLLMHook called
> PostLLMHook called
> HTTPTransportStreamChunkHook called (per chunk)
> ```

> [tab] v1.4.x (non-streaming)
>
> ```
> HTTPTransportPreHook called
> PreLLMHook called
> PostLLMHook called
> HTTPTransportPostHook called
> ```

> [tab] v1.4.x (streaming)
>
> ```
> HTTPTransportPreHook called
> PreLLMHook called
> PostLLMHook called
> HTTPTransportStreamChunkHook called (per chunk)
> ```

> [tab] v1.3.x
>
> ```
> TransportInterceptor called
> PreHook called
> PostHook called
> ```

## Stateful Plugins

For plugins that need to maintain state across requests:

```go theme={null}
package main

import (
	"fmt"
	"sync"
	"github.com/maximhq/bifrost/core/schemas"
)

var (
	requestCount int64
	mu           sync.Mutex
)

func PreLLMHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.LLMPluginShortCircuit, error) {
	mu.Lock()
	requestCount++
	count := requestCount
	mu.Unlock()

	ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("request count: %d", count))
	// Use count for rate limiting, metrics, etc.
	return req, nil, nil
}
```

## Error Handling with Fallbacks

Control whether Bifrost should try fallback providers:

```go theme={null}
func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
	if bifrostErr != nil {
		// Allow fallbacks for rate limit errors
		if bifrostErr.Error.Type != nil && *bifrostErr.Error.Type == "rate_limit" {
			ctx.Log(schemas.LogLevelWarn, "rate limit hit, allowing fallbacks")
			allowFallbacks := true
			bifrostErr.AllowFallbacks = &allowFallbacks
		} else {
			// Don't try fallbacks for auth errors
			ctx.Log(schemas.LogLevelError, "auth error, blocking fallbacks")
			allowFallbacks := false
			bifrostErr.AllowFallbacks = &allowFallbacks
		}
	}
	return resp, bifrostErr, nil
}
```

## Caching Plugin Example

```go theme={null}
var cache sync.Map

func PreLLMHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.LLMPluginShortCircuit, error) {
	// Generate cache key from request
	key := generateCacheKey(req)

	// Check cache
	if cached, ok := cache.Load(key); ok {
		ctx.Log(schemas.LogLevelDebug, "cache hit")
		return req, &schemas.LLMPluginShortCircuit{
			Response: cached.(*schemas.BifrostResponse),
		}, nil
	}

	ctx.Log(schemas.LogLevelDebug, "cache miss")
	return req, nil, nil
}

func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
	if resp != nil && bifrostErr == nil {
		// Store in cache
		key := generateCacheKeyFromResponse(resp)
		cache.Store(key, resp)
		ctx.Log(schemas.LogLevelDebug, "response cached")
	}
	return resp, bifrostErr, nil
}
```

## Plugin Fails to Load

Error: plugin: not a plugin file

Solution: Ensure you built with -buildmode=plugin:

```bash theme={null}
go build -buildmode=plugin -o plugin.so main.go
```
