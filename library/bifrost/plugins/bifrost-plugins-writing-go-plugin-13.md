---
title: "Writing Go Plugins: Understanding Each Function (cont. 14)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 14)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-12.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-14.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 14).

## Understanding Each Function (cont. 14)

```go theme={null}
func PostMCPConnectionHook(ctx *schemas.BifrostContext, resp *schemas.BifrostMCPConnectResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostMCPConnectResponse, *schemas.BifrostError, error) {
    if bifrostErr != nil {
        // bifrostErr.Error is a *ErrorField — can be nil for some failure
        // shapes (e.g. network-level handshake errors). Guard before deref.
        if bifrostErr.Error != nil {
            ctx.Log(schemas.LogLevelError, fmt.Sprintf("MCP handshake failed: %s", bifrostErr.Error.Message))
        }
        return resp, bifrostErr, nil
    }
    if resp != nil && resp.ServerInfo != nil {
        ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("connected to %s v%s (protocol %s)", resp.ServerInfo.Name, resp.ServerInfo.Version, resp.ProtocolVersion))
    }
    if resp != nil && resp.ServerCapabilities != nil && !resp.ServerCapabilities.Tools {
        ctx.Log(schemas.LogLevelWarn, fmt.Sprintf("server %q does not advertise Tools capability", resp.ExtraFields.ClientName))
    }
    return resp, bifrostErr, nil
}
```

#### PreMCPHook(ctx, req) <sup>v1.5.x+</sup>

Runs before each MCP envelope request (ping / list\_tools / execute\_tool). Use this to:

* Apply per-tool allowlists or governance
* Cache tool-list responses (short-circuit ListTools with a cached value)
* Add request metadata to context for downstream PostMCPHook

Key points:

## Understanding Each Function (cont. 15)

* The envelope is request-type-discriminated via req.RequestType — always early-out for non-tool-execute envelopes unless you specifically want to observe ping/list\_tools. The req.RequestType.IsExecuteTool() helper exists for exactly this guard
* For tool-execute requests, use req.GetToolName() to read the tool name regardless of which deprecated sub-request shape is populated (chat-tool-call vs responses-tool-call vs the future unified execute-tool)
* Return (req, &MCPPluginShortCircuit{Error: ...}, nil) to block the call
* Return (req, &MCPPluginShortCircuit{Response: ...}, nil) to short-circuit with a synthetic result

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

#### PostMCPHook(ctx, resp, bifrostErr) <sup>v1.5.x+</sup>

Runs after each MCP envelope request completes (successfully or with error). Use this to:

* Record tool-call latency or usage metrics
* Transform error responses
* Update audit trails set by PreMCPHook via context

Key points:

* Like Post LLM hook, runs in reverse order of pre-hooks across the plugin chain
* The originating request type is available on the response via resp.ExtraFields.MCPRequestType (and on errors via bifrostErr.ExtraFields.MCPRequestType), so the same IsExecuteTool() early-out pattern works here too
* Latency in milliseconds is on resp.ExtraFields.Latency
