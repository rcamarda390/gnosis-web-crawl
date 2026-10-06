---
title: "Writing Go Plugins: Understanding Each Function (cont. 11)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 11)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-10", "bifrost-plugins-writing-go-plugin-12"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 11).

## Understanding Each Function (cont. 11)

* **Mutable fields** (changes are honored by Bifrost): `ConnectionString`, `Headers`, `StdioCommand`, `StdioArgs`
* **Observe-only fields** (mutations are ignored): `ClientName`, `ConnectionType`, `AuthType` — changing them mid-flight would break the rest of the connect codepath
* `Headers` mutations are silently dropped on `STDIO` and `InProcess` transports — check `req.ConnectionType` before injecting
* Return `(req, nil, nil)` to continue with the (possibly mutated) request
* Return `(req, &MCPConnectionShortCircuit{Error: ...}, nil)` to refuse the connection
* Return `(req, &MCPConnectionShortCircuit{Response: ...}, nil)` to synthesize a successful handshake (rare — mostly for testing)

```go theme={null}
func PreMCPConnectionHook(ctx *schemas.BifrostContext, req *schemas.BifrostMCPConnectRequest) (*schemas.BifrostMCPConnectRequest, *schemas.MCPConnectionShortCircuit, error) {
    ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("Connecting MCP client: %s (type=%s, auth=%s)", req.ClientName, req.ConnectionType, req.AuthType))

    // Refuse blocklisted clients with a clear 403.
    if isBlocked(req.ClientName) {
        return req, &schemas.MCPConnectionShortCircuit{
            Error: &schemas.BifrostError{
                StatusCode: schemas.Ptr(403),
                Error: &schemas.ErrorField{
                    Message: fmt.Sprintf("client %q is not permitted", req.ClientName),
                },
            },
        }, nil
    }

    // Inject an audit header — only meaningful for HTTP/SSE; stdio/inprocess ignore Headers.
    if req.ConnectionType == schemas.MCPConnectionTypeHTTP || req.ConnectionType == schemas.MCPConnectionTypeSSE {
        if req.Headers == nil {
            req.Headers = make(map[string]string)
        }
        req.Headers["X-My-Audit"] = "bifrost-connect:" + req.ClientName
    }

    return req, nil, nil
}
```

#### `PostMCPConnectionHook(ctx, resp, bifrostErr)` <sup>v1.5.x+</sup>

## Understanding Each Function (cont. 12)

Runs after the upstream initialize handshake. Use this to:

* Read `ServerInfo`, `ProtocolVersion`, and `ServerCapabilities` from the negotiated handshake
* Gate downstream behavior on advertised capabilities (e.g. warn if a server doesn't advertise `Tools`)
* Transform handshake errors before they surface to the caller

Key points:

* On handshake failure, `resp` is `nil` and `bifrostErr` is populated
* Mutating `resp` is allowed but rarely useful — the handshake result is already cached by the connect pipeline
* Return the values unchanged to pass through; return a modified `bifrostErr` to transform errors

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

#### `PreMCPHook(ctx, req)` <sup>v1.5.x+</sup>

Runs before each MCP envelope request (ping / list\_tools / execute\_tool). Use this to:
