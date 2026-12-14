---
title: "Writing Go Plugins: Carrying HTTP metadata into realtime and Live sessions"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Carrying HTTP metadata into realtime and Live sessions."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-4.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-6.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Carrying HTTP metadata into realtime and Live sessions.

## Carrying HTTP metadata into realtime and Live sessions

Native realtime and Live handlers create a fresh session context because the HTTP
setup request ends before the session does. A custom value written with
ctx.SetValue in HTTPTransportPreHook is request-local and is not automatically
copied into that session.

Use ctx.SetValueForRealtimeTurns to set a value and explicitly include it in the
session snapshot. Read it with ctx.Value in PreLLMHook or PostLLMHook as usual:

```go theme={null}
type metadataKey uint8

const userIDKey metadataKey = 0

// HTTPTransportPreHook attaches demonstration metadata to this connection.
func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
    // This header is metadata, not proof of the caller's identity. For access
    // decisions, use a user identifier established by your authentication flow.
    if userID := req.CaseInsensitiveHeaderLookup("X-Example-User-ID"); userID != "" {
        ctx.SetValueForRealtimeTurns(userIDKey, userID)
    }
    return nil, nil
}

// PostLLMHook reads the setup metadata on each native realtime turn or Live unit.
func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
    if userID, _ := ctx.Value(userIDKey).(string); userID != "" {
        // Use userID for your plugin's tracking. Avoid logging personal data.
    }
    return resp, bifrostErr, nil
}
```

This applies to Bifrost's native realtime WebSocket and WebRTC paths and to Live
session billing units. A Live billing unit can be a voice window or a backend
request, so it is not necessarily a conversation turn. HTTP transport hooks run
on the setup request, not on every WebSocket frame. A plugin that takes ownership
of the socket must manage context propagation itself.

## Carrying HTTP metadata into realtime and Live sessions (cont. 1)

Each setup request owns its opt-in key set. Bifrost snapshots the current values
into that session and copies them into each turn or billing unit. Later writes to
a turn's context stay local to that turn. Writes after the setup snapshot do not
update the session. Separate connections have independent maps, with no global
session registry. The copied values can be retained until the session ends.

> [!WARNING]
>
> Only opt in small, immutable metadata under plugin-owned typed keys, such as user
> or tenant identifiers. Copies are shallow: pointers, maps, slices, and byte buffers
> still refer to the same underlying data. Copy request-backed data before storing
> it, and do not retain credentials, HTTP contexts, traces, callbacks, readers, or
> channels. Existing restricted-write rules still apply, auth-resolved values take
> precedence, and transport trace IDs are never inherited.

The [realtime-hooks example](https://github.com/maximhq/bifrost/tree/dev/examples/plugins/realtime-hooks)
includes the HTTP setter and reads the value alongside per-unit usage and cost.
Build native plugins against the same core revision and Go toolchain as the
gateway to use this method.
