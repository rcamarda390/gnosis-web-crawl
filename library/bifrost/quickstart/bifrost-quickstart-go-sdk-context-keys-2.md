---
title: "Context Keys: Session Stickiness (Session ID)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Context Keys: Session Stickiness (Session ID)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys-3.md
---

# Context Keys

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Context Keys: Session Stickiness (Session ID).

## Session Stickiness (Session ID)

Keep a session on what served it before: the provider that last served it, when routing still offers that provider, and the key that last served it within that provider. A request that names its provider is never reordered; only the key level applies to it. Useful for keeping provider prompt caches warm across a conversation, predictable rate-limit buckets, and cost attribution per user.

Bindings are written when a request is served, never when it fails. A later request with the same session ID puts the bound provider first among the routes the hooks produced and uses the bound key while it remains eligible; a key that is no longer in the supported set (disabled, removed, or model support changed) is dropped and the next served request rebinds. A fallback that serves becomes the session's new home. Decisions the session made are recorded in the request's routing logs under the session-affinity engine.

> [!NOTE]
>
> The policy that picks and keeps the key is BifrostConfig.SessionAffinity. When it is unset, Bifrost's own default applies: it needs a KVStore in BifrostConfig, binds the session to the key selected for its first request, and scopes bindings to the virtual key and user the request's grant identity is attributed to, so a session id reused by another caller does not share them. A custom SessionAffinity may keep its state elsewhere and scope it differently.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeySessionID, "user-123-session-abc")
```

## Session TTL

Controls how long the session bindings are kept. If not set, Bifrost uses a default TTL of 1 hour. The TTL is refreshed by each served request so active sessions do not expire.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeySessionTTL, 30*time.Minute)
```

## Session Affinity Switch

Whether a request lets its session decide where it goes. On by default; false leaves the provider to routing and the key to key selection, and writes no session state for the request.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeySessionAffinity, false)
```

## Request ID

Set a custom request ID for tracking and correlation.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeyRequestID, "req-12345-abc")
```

## Custom URL Path

Append a custom path to the provider's base URL. Useful for accessing provider-specific endpoints.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeyURLPath, "/custom/endpoint")
```

## Stream Idle Timeout

Set a per-chunk idle timeout for streaming responses. If no chunk arrives within this duration, the stream is considered stalled and cancelled.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeyStreamIdleTimeout, 10*time.Second)
```

## Raw Request Body

Send a raw request body instead of Bifrost's standardized format. The provider receives your payload as-is. You must both set the context key AND populate RawRequestBody on the request.

```go theme={null}
rawPayload := []byte(`{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}],
    "custom_field": "provider-specific-value"
}`)

bfCtx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
bfCtx.SetValue(schemas.BifrostContextKeyUseRawRequestBody, true)

response, err := client.ChatCompletionRequest(bfCtx, &schemas.BifrostChatRequest{
    Provider:       schemas.OpenAI,
    Model:          "gpt-4o",
    RawRequestBody: rawPayload,
})
```

> [!NOTE]
>
> When using raw request body, Bifrost bypasses its request conversion and sends your payload directly to the provider. You are responsible for ensuring the payload matches the provider's expected format.
