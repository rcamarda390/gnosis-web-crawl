---
title: "Writing Go Plugins: Understanding Each Function (cont. 15)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 15)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-12", "bifrost-plugins-writing-go-plugin-14"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 15).

## Understanding Each Function (cont. 15)

In both cases, write the header into `BifrostContextKeyMCPExtraHeaders` from `PreMCPHook`. Bifrost re-reads that key on every outgoing wire call over the shared connection, so a single hook covers ping, list\_tools, and execute\_tool, and refreshed values take effect on the very next call with no reconnect. The example below stamps the signed-in user's email; anything you can compute in the hook (a token fetched from a secrets manager, a tenant ID resolved from the virtual key) is injected the same way.

## Understanding Each Function (cont. 16)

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

## Understanding Each Function (cont. 17)

<Note>
  `BifrostContextKeyUserEmail` is only populated on Enterprise deployments with [user provisioning (OIDC + SCIM)](../enterprise/user-provisioning) enabled; elsewhere it is always empty, making this exact plugin a no-op. Treat the email header as just one example of the pattern: any header can be injected this way. The inbound request headers are also available on the context under `BifrostContextKeyRequestHeaders` (a `map[string]string` with lowercased keys), so a value the caller sent can be transformed and re-injected too.
</Note>

Key points:

* **The per-client allowlist still applies.** At execution time every header in `BifrostContextKeyMCPExtraHeaders` (plugin-injected or caller-forwarded) is checked against the MCP client's `allowed_extra_headers`. Add `X-User-Email` (or `"*"`) to each client that should receive it, otherwise the header is silently dropped on the wire. Note the allowlist is delivery gating, not privacy scoping: a client configured with `"*"` accepts every injected header, so restrict sensitive headers to their intended destination in the hook itself (the `req.ClientName` guard above).
* **HTTP and SSE only.** STDIO and in-process transports carry no HTTP headers, so the injection is a no-op for them.
* The Connect hooks are the wrong place for this: Connect runs once per shared transport, before any per-request identity exists, so there is no single caller to stamp. Per-request identity belongs in the envelope hooks.
* The other MCP hook symbols don't need to be exported for this plugin to load; the loader treats each hook as optional.

#### `Cleanup() error`

Called on Bifrost shutdown. Use this to:

* Close database connections
* Flush buffers
* Save state
* Release resources
