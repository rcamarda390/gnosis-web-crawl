---
title: "Writing Go Plugins: Understanding Each Function (cont. 7)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 7)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-8", "bifrost-plugins-writing-go-plugin-10"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 7).

## Understanding Each Function (cont. 7)

    <Warning>
      This function is **only called** when using `bifrost-http`. It's **not invoked** when using Bifrost as a Go SDK.
    </Warning>
  </Tab>
</Tabs>

#### `PreRequestHook(...)` <sup>v1.6.x+</sup>

Called **once per top-level request**, before any provider call and before `PreLLMHook`. This is the **routing phase**: it's where plugins decide which provider, model, and fallbacks the request should be sent to.

Use this for:

* **Routing decisions**: governance rules, virtual-key load balancing, geo/tier routing
* **Provider resolution**: filling in `req.Provider` for unprefixed model names (the built-in `model-catalog-resolver` does this as the last routing layer)
* **Fallback chain construction**: populating `req.Fallbacks` based on policy

**Why a separate hook from `PreLLMHook`:**

| Aspect | `PreRequestHook` | `PreLLMHook` |
| - | - | - |
| Runs | Once per request | Once per provider attempt (re-runs on each fallback) |
| Provider/Model mutations | **Commit and propagate** to every attempt | No-op for `Provider`/`Model` (overwritten by core) |
| Use for | Routing decisions | Request transforms, caching, validation |
| Short-circuit | No | Yes (can return a synthetic response) |
| Error semantics | Non-blocking (logged, pipeline continues) | Non-blocking (logged, pipeline continues) |

**Routing Example:**

## Understanding Each Function (cont. 8)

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

**Two helpers worth knowing when writing routing logic:**

* `ctx.AppendRoutingEngineLog(engine, level, message)` — emits a structured log entry visible in observability tools. Use it to explain *why* a routing decision was made.
* `schemas.AppendToContextList(ctx, schemas.BifrostContextKeyRoutingEnginesUsed, engineName)` — records which routing engine(s) participated. Surfaces in telemetry as `routing.engines_used`.

<Info>
  **Plugin order matters for routing.** Built-in routing plugins run in this order within `PreRequestHook`: governance routing rules → governance VK load balancing → enterprise load balancer → model-catalog-resolver (final fallback). Custom plugins can slot in via `placement` + `order` — see [Plugin Sequencing](./sequencing).
</Info>

<Info>
  **Errors are non-blocking.** Returning a non-nil error from `PreRequestHook` logs a warning but does NOT fail the request — the pipeline continues with the next plugin. The core validates `req.Provider` after all `PreRequestHook` plugins have run; an unresolved provider returns a 400 to the caller.
</Info>

#### `PreLLMHook(...)`

Called before each provider request. Use this to:
