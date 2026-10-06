---
title: "Writing Go Plugins: Understanding Each Function (cont. 9)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 9)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-9", "bifrost-plugins-writing-go-plugin-11"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 9).

## Understanding Each Function (cont. 9)

* Modify request parameters
* Add logging or monitoring
* Implement caching (check cache, return cached response)
* Apply governance rules (rate limiting, budget checks)
* **Short-circuit** to skip provider calls

**Short-Circuiting Example:**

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

#### `PostLLMHook(...)`

Called after provider responses (or short-circuits). Use this to:

* Transform responses
* Log response data
* Store responses in cache
* Handle errors or implement fallback logic
* Add custom metadata

**Response Transformation Example:**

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

Plugins can also intercept traffic going through the **MCP gateway** (Bifrost's Model Context Protocol surface) by exporting any of four optional symbols. These are separate from the LLM hooks above — the LLM hooks fire for `/v1/chat/completions` / `/v1/responses` style traffic; the MCP hooks fire for ping / list\_tools / execute\_tool / connect operations on configured MCP clients.

The MCP surface splits into two lifecycle stages with two hook pairs each:

## Understanding Each Function (cont. 10)

| Stage | Hook pair | Request type | Fires |
| - | - | - | - |
| **Connect** (transport setup) | `PreMCPConnectionHook` / `PostMCPConnectionHook` | `*BifrostMCPConnectRequest` | Once per MCP client when its transport is being established |
| **Envelope** (per-call) | `PreMCPHook` / `PostMCPHook` | `*BifrostMCPRequest` | Per ping / list\_tools / execute\_tool call after Connect has succeeded |

Connect carries transport-level inputs (URL, headers, stdio args) that don't apply post-connection, so it's handled separately by a typed interface. A plugin can implement both pairs, just the envelope pair, or just the Connect pair — export whichever symbols you need. The `.so` loader treats every MCP hook as optional.

<Note>
  Connect short-circuits use `*MCPConnectionShortCircuit` (typed Connect response). Envelope short-circuits use `*MCPPluginShortCircuit` (generic envelope wrapper). They look similar but are not interchangeable — Connect doesn't go through the envelope path.
</Note>

#### `PreMCPConnectionHook(ctx, req)` <sup>v1.5.x+</sup>

Runs when a configured MCP client's transport is being brought up. Use this to:

* Inject transport-level headers (HTTP/SSE clients)
* Mutate `StdioCommand` / `StdioArgs` for stdio transports
* Refuse a connection (short-circuit with an error) based on client name / auth type

Key points:
