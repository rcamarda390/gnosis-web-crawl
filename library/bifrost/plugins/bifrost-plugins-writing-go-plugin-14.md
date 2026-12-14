---
title: "Writing Go Plugins: Understanding Each Function (cont. 16)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 16)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-13.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-15.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 16).

## Understanding Each Function (cont. 16)

```go theme={null}
func PostMCPHook(ctx *schemas.BifrostContext, resp *schemas.BifrostMCPResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostMCPResponse, *schemas.BifrostError, error) {
    if resp != nil && resp.ExtraFields.MCPRequestType.IsExecuteTool() {
        ctx.Log(schemas.LogLevelInfo, fmt.Sprintf("tool %s completed in %dms", resp.ExtraFields.ToolName, resp.ExtraFields.Latency))
    }
    return resp, bifrostErr, nil
}
```

> [!TIP]
>
> The full working example covering all four MCP hooks (envelope + Connect) lives at [examples/plugins/mcp-only](https://github.com/maximhq/bifrost/tree/main/examples/plugins/mcp-only). Use it as a starting point rather than retyping the boilerplate.

#### Recipe: injecting dynamic headers server-side <sup>v1.5.x+</sup>

[Header forwarding](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) covers the case where the caller supplies per-request header values. Sometimes the value has to be computed server-side instead:

* An identity header the caller must not control, like the authenticated user's email for per-user authorization upstream
* A dynamic value on a shared MCP connection, like a short-lived service token or a per-request correlation ID, which the static headers field cannot express because it is fixed at configuration time

In both cases, write the header into BifrostContextKeyMCPExtraHeaders from PreMCPHook. Bifrost re-reads that key on every outgoing wire call over the shared connection, so a single hook covers ping, list\_tools, and execute\_tool, and refreshed values take effect on the very next call with no reconnect. The example below stamps the signed-in user's email; anything you can compute in the hook (a token fetched from a secrets manager, a tenant ID resolved from the virtual key) is injected the same way.

## Understanding Each Function (cont. 17)

```go theme={null}
const (
    userEmailHeader = "X-User-Email"
    targetClient    = "acme_api"
)

// No IsExecuteTool() early-out here: the header should ride along on pings
// and tool-list refreshes too, not just tool executions.
func PreMCPHook(ctx *schemas.BifrostContext, req *schemas.BifrostMCPRequest) (*schemas.BifrostMCPRequest, *schemas.MCPPluginShortCircuit, error) {
    // Scope the injection to the client meant to receive identity. The
    // extra-headers map feeds every outgoing MCP call on this request, so
    // without this guard any client whose allowed_extra_headers permits the
    // header (including "*") would receive the user's email.
    if req.ClientName != targetClient {
        return req, nil, nil
    }

    // Populated by the auth middleware when the request carries a signed-in
    // user; empty otherwise (e.g. an unauthenticated health check).
    email, _ := ctx.Value(schemas.BifrostContextKeyUserEmail).(string)
    if email == "" {
        return req, nil, nil
    }

    // Merge rather than overwrite: the HTTP transport layer or an earlier
    // plugin may already have populated this map with caller-forwarded headers.
    merged := make(map[string][]string)
    if existing, ok := ctx.Value(schemas.BifrostContextKeyMCPExtraHeaders).(map[string][]string); ok {
        for k, v := range existing {
            merged[k] = v
        }
    }
    merged[userEmailHeader] = []string{email}
    ctx.SetValue(schemas.BifrostContextKeyMCPExtraHeaders, merged)

    return req, nil, nil
}
```
