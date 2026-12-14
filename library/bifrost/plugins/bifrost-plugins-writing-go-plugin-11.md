---
title: "Writing Go Plugins: Understanding Each Function (cont. 10)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 10)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-10.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-12.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 10).

## Understanding Each Function (cont. 10)

```go theme={null}
func PreRequestHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) error {
	provider, model, _ := req.GetRequestFields()

	// Route premium-tier requests to a faster provider
	if tier := ctx.Value(schemas.BifrostContextKey("x-tier")); tier == "premium" && provider == "openai" {
		req.SetProvider(schemas.Anthropic)
		req.SetModel("claude-3-5-sonnet")
		// Emit a routing-engine log entry so users can see why this decision was made
		ctx.AppendRoutingEngineLog(schemas.RoutingEngineRoutingRule, schemas.LogLevelInfo,
			fmt.Sprintf("Routed %s to anthropic/claude-3-5-sonnet (tier=premium)", model))
		schemas.AppendToContextList(ctx, schemas.BifrostContextKeyRoutingEnginesUsed,
			schemas.RoutingEngineRoutingRule)
	}
	return nil
}
```

Two helpers worth knowing when writing routing logic:

* ctx.AppendRoutingEngineLog(engine, level, message) — emits a structured log entry visible in observability tools. Use it to explain *why* a routing decision was made.
* schemas.AppendToContextList(ctx, schemas.BifrostContextKeyRoutingEnginesUsed, engineName) — records which routing engine(s) participated. Surfaces in telemetry as routing.engines_used.

> [!NOTE]
>
> Plugin order matters for routing. Built-in routing plugins run in this order within PreRequestHook: governance routing rules → governance VK load balancing → enterprise load balancer → model-catalog-resolver (final fallback). Custom plugins can slot in via placement + order — see [Plugin Sequencing](by-subject/bifrost/plugins/bifrost-plugins-sequencing.md).

> [!NOTE]
>
> Errors are non-blocking. Returning a non-nil error from PreRequestHook logs a warning but does NOT fail the request — the pipeline continues with the next plugin. The core validates req.Provider after all PreRequestHook plugins have run; an unresolved provider returns a 400 to the caller.

#### PreLLMHook(...)

Called before each provider request. Use this to:

## Understanding Each Function (cont. 11)

* Modify request parameters
* Add logging or monitoring
* Implement caching (check cache, return cached response)
* Apply governance rules (rate limiting, budget checks)
* Short-circuit to skip provider calls

Short-Circuiting Example:

```go theme={null}
func PreLLMHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.LLMPluginShortCircuit, error) {
	// Return cached response without calling provider
	if cachedResponse := checkCache(req) {
		return req, &schemas.LLMPluginShortCircuit{
			Response: cachedResponse,
		}, nil
	}
	return req, nil, nil
}
```

#### PostLLMHook(...)

Called after provider responses (or short-circuits). Use this to:

* Transform responses
* Log response data
* Store responses in cache
* Handle errors or implement fallback logic
* Add custom metadata

Response Transformation Example:

```go theme={null}
func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
	if resp != nil && resp.ChatResponse != nil {
		// Add custom metadata
		resp.ChatResponse.ExtraFields.RawResponse = map[string]interface{}{
			"plugin_processed": true,
			"timestamp": time.Now().Unix(),
		}
	}
	return resp, bifrostErr, nil
}
```

#### MCP plugin hooks overview <sup>v1.5.x+</sup>

Plugins can also intercept traffic going through the MCP gateway (Bifrost's Model Context Protocol surface) by exporting any of four optional symbols. These are separate from the LLM hooks above — the LLM hooks fire for /v1/chat/completions / /v1/responses style traffic; the MCP hooks fire for ping / list\_tools / execute\_tool / connect operations on configured MCP clients.

The MCP surface splits into two lifecycle stages with two hook pairs each:
