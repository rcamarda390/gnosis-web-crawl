---
title: "Writing Go Plugins: Understanding Each Function (cont. 12)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 12)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-11.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-13.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 12).

## Understanding Each Function (cont. 12)

| Stage | Hook pair | Request type | Fires |
| - | - | - | - |
| Connect (transport setup) | PreMCPConnectionHook / PostMCPConnectionHook | *BifrostMCPConnectRequest | Once per MCP client when its transport is being established |
| Envelope (per-call) | PreMCPHook / PostMCPHook | *BifrostMCPRequest | Per ping / list\_tools / execute\_tool call after Connect has succeeded |

Connect carries transport-level inputs (URL, headers, stdio args) that don't apply post-connection, so it's handled separately by a typed interface. A plugin can implement both pairs, just the envelope pair, or just the Connect pair — export whichever symbols you need. The .so loader treats every MCP hook as optional.

> [!NOTE]
>
> Connect short-circuits use *MCPConnectionShortCircuit (typed Connect response). Envelope short-circuits use *MCPPluginShortCircuit (generic envelope wrapper). They look similar but are not interchangeable — Connect doesn't go through the envelope path.

#### PreMCPConnectionHook(ctx, req) <sup>v1.5.x+</sup>

Runs when a configured MCP client's transport is being brought up. Use this to:

* Inject transport-level headers (HTTP/SSE clients)
* Mutate StdioCommand / StdioArgs for stdio transports
* Refuse a connection (short-circuit with an error) based on client name / auth type

Key points:

* Mutable fields (changes are honored by Bifrost): ConnectionString, Headers, StdioCommand, StdioArgs
* Observe-only fields (mutations are ignored): ClientName, ConnectionType, AuthType — changing them mid-flight would break the rest of the connect codepath
* Headers mutations are silently dropped on STDIO and InProcess transports — check req.ConnectionType before injecting
* Return (req, nil, nil) to continue with the (possibly mutated) request
* Return (req, &MCPConnectionShortCircuit{Error: ...}, nil) to refuse the connection
* Return (req, &MCPConnectionShortCircuit{Response: ...}, nil) to synthesize a successful handshake (rare — mostly for testing)

## Understanding Each Function (cont. 13)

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

#### PostMCPConnectionHook(ctx, resp, bifrostErr) <sup>v1.5.x+</sup>

Runs after the upstream initialize handshake. Use this to:

* Read ServerInfo, ProtocolVersion, and ServerCapabilities from the negotiated handshake
* Gate downstream behavior on advertised capabilities (e.g. warn if a server doesn't advertise Tools)
* Transform handshake errors before they surface to the caller

Key points:

* On handshake failure, resp is nil and bifrostErr is populated
* Mutating resp is allowed but rarely useful — the handshake result is already cached by the connect pipeline
* Return the values unchanged to pass through; return a modified bifrostErr to transform errors
