---
title: "Writing Go Plugins: Understanding Each Function (cont. 13)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 13)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-11", "bifrost-plugins-writing-go-plugin-13"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 13).

## Understanding Each Function (cont. 13)

* Apply per-tool allowlists or governance
* Cache tool-list responses (short-circuit ListTools with a cached value)
* Add request metadata to context for downstream PostMCPHook

Key points:

* The envelope is request-type-discriminated via `req.RequestType` — **always early-out for non-tool-execute envelopes** unless you specifically want to observe ping/list\_tools. The `req.RequestType.IsExecuteTool()` helper exists for exactly this guard
* For tool-execute requests, use `req.GetToolName()` to read the tool name regardless of which deprecated sub-request shape is populated (chat-tool-call vs responses-tool-call vs the future unified execute-tool)
* Return `(req, &MCPPluginShortCircuit{Error: ...}, nil)` to block the call
* Return `(req, &MCPPluginShortCircuit{Response: ...}, nil)` to short-circuit with a synthetic result

```go theme={null}
func PreMCPHook(ctx *schemas.BifrostContext, req *schemas.BifrostMCPRequest) (*schemas.BifrostMCPRequest, *schemas.MCPPluginShortCircuit, error) {
    // Only gate execute-tool envelopes; let ping/list_tools through.
    if !req.RequestType.IsExecuteTool() {
        return req, nil, nil
    }

    toolName := req.GetToolName()
    if isBlocked(toolName) {
        return req, &schemas.MCPPluginShortCircuit{
            Error: &schemas.BifrostError{
                StatusCode: schemas.Ptr(403),
                Error: &schemas.ErrorField{
                    Message: fmt.Sprintf("tool %q is not allowed", toolName),
                },
            },
        }, nil
    }
    return req, nil, nil
}
```

#### `PostMCPHook(ctx, resp, bifrostErr)` <sup>v1.5.x+</sup>

Runs after each MCP envelope request completes (successfully or with error). Use this to:

* Record tool-call latency or usage metrics
* Transform error responses
* Update audit trails set by `PreMCPHook` via context

Key points:

## Understanding Each Function (cont. 14)

* Like Post LLM hook, runs in **reverse order** of pre-hooks across the plugin chain
* The originating request type is available on the response via `resp.ExtraFields.MCPRequestType` (and on errors via `bifrostErr.ExtraFields.MCPRequestType`), so the same `IsExecuteTool()` early-out pattern works here too
* Latency in milliseconds is on `resp.ExtraFields.Latency`

```go theme={null}
func PostMCPHook(ctx *schemas.BifrostContext, resp *schemas.BifrostMCPResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostMCPResponse, *schemas.BifrostError, error) {
    if resp != nil && resp.ExtraFields.MCPRequestType.IsExecuteTool() {
        ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("tool %s completed in %dms", resp.ExtraFields.ToolName, resp.ExtraFields.Latency))
    }
    return resp, bifrostErr, nil
}
```

<Tip>
  The full working example covering all four MCP hooks (envelope + Connect) lives at [`examples/plugins/mcp-only`](https://github.com/maximhq/bifrost/tree/main/examples/plugins/mcp-only). Use it as a starting point rather than retyping the boilerplate.
</Tip>

#### Recipe: injecting dynamic headers server-side <sup>v1.5.x+</sup>

[Header forwarding](../mcp/connecting-to-servers#forwarding-request-headers-to-mcp-servers) covers the case where the **caller** supplies per-request header values. Sometimes the value has to be computed server-side instead:

* An **identity header the caller must not control**, like the authenticated user's email for per-user authorization upstream
* A **dynamic value on a shared MCP connection**, like a short-lived service token or a per-request correlation ID, which the static `headers` field cannot express because it is fixed at configuration time
