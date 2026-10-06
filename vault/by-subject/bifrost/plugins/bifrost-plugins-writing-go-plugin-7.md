---
title: "Writing Go Plugins: Understanding Each Function (cont. 3)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 3)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-6", "bifrost-plugins-writing-go-plugin-8"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 3).

## Understanding Each Function (cont. 3)

    * Derive a virtual key from an upstream identity header
    * Rewrite or normalise an `Authorization` header before it is validated
    * Reject a request outright with a custom response
    * Native .so plugins join the phase by exporting an `HTTPTransportPreAuthHook` symbol

    Key points:

    * Receives serializable `*HTTPRequest` (not raw fasthttp)
    * Carries the same request shape as `HTTPTransportPreHook` - headers, query, path params and body - and the same mutations apply, so a hook can move between the two phases by renaming
    * Modifying `req.Method` or `req.Path` fails the request with `409`
    * Return `(nil, nil)` to continue to authentication, request modifications applied
    * Return `(*HTTPResponse, nil)` to short-circuit with response
    * Return `(nil, error)` to short-circuit with error
    * No post-hook counterpart: `HTTPTransportPostHook` pairs with `HTTPTransportPreHook`, and a request rejected by authentication runs neither

    #### `HTTPTransportPreHook(ctx, req)`

    **HTTP transport only.** Intercepts requests BEFORE they enter Bifrost core and AFTER the transport has
    authenticated them, so the resolved caller identity is already on `ctx`. Use this to:

    * Modify request headers, body, or query params in-place
    * Short-circuit with a custom response
    * Store values in `BifrostContext` for use in other hooks
    * Works with both native .so and WASM plugins

    <Warning>
      **Changed in v2.0.** This hook used to run before authentication. A credential written here is now set
      too late to be authenticated against - move that work to `HTTPTransportPreAuthHook`. Nothing errors
      either way: where authentication rejects the request this hook never runs, and where it permits the
      request the hook runs and its header still reaches components downstream of it.
    </Warning>

    Key points:

## Understanding Each Function (cont. 4)

    * Receives serializable `*HTTPRequest` (not raw fasthttp)
    * Modify `req.Headers`, `req.Body`, `req.Query` directly
    * Return `(nil, nil)` to continue to next plugin/handler
    * Return `(*HTTPResponse, nil)` to short-circuit with response
    * Return `(nil, error)` to short-circuit with error

    #### `HTTPTransportPostHook(ctx, req, resp)`

    **HTTP transport only.** Intercepts responses AFTER they exit Bifrost core. Use this to:

    * Modify response headers or body in-place
    * Log or monitor response data
    * Access context values set in pre-hook
    * Called in **reverse order** of pre-hooks

    Key points:

    * Receives both `*HTTPRequest` and `*HTTPResponse`
    * Modify `resp.Headers`, `resp.Body`, `resp.StatusCode` directly
    * Return `nil` to continue to next plugin/handler
    * Return `error` to short-circuit with error and skip remaining post-hooks
    * **NOT called for streaming responses** - use `HTTPTransportStreamChunkHook` instead

    #### `HTTPTransportStreamChunkHook(ctx, req, chunk)`

    **HTTP transport only.** Intercepts streaming response chunks BEFORE they're written to the client. Use this to:

    * Modify streaming chunks in real-time
    * Filter/skip specific chunks
    * Log or monitor streaming data
    * Called in **reverse order** of pre-hooks

    Key points:

    * Receives a `*schemas.BifrostStreamChunk` typed struct (not raw bytes)
    * The struct contains one non-nil field based on the response type (chat, text completion, responses, speech, transcription, image generation, or error)
    * Return `(chunk, nil)` to pass through unchanged
    * Return `(nil, nil)` to skip/filter the chunk entirely
    * Return `(modifiedChunk, nil)` to return a modified chunk
    * Return `(nil, error)` to send error to client and stop streaming

    <Warning>
      `HTTPTransportPostHook` is **NOT called** for streaming responses. Use `HTTPTransportStreamChunkHook` to intercept streaming data.
    </Warning>
