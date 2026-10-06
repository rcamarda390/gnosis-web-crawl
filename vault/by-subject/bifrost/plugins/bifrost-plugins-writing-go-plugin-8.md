---
title: "Writing Go Plugins: Understanding Each Function (cont. 5)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 5)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-7", "bifrost-plugins-writing-go-plugin-9"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 5).

## Understanding Each Function (cont. 5)

    <Note>
      **Header and Query Parameter Lookups**: Use the case-insensitive helper methods for reading headers and query parameters:

      ```go theme={null}
      // ✅ Correct - use helper methods for case-insensitive lookup
      contentType := req.CaseInsensitiveHeaderLookup("Content-Type")
      apiKey := req.CaseInsensitiveQueryLookup("api_key")

      // Also works with any casing
      contentType := req.CaseInsensitiveHeaderLookup("content-type")
      contentType := req.CaseInsensitiveHeaderLookup("CONTENT-TYPE")

      // For setting headers, use direct map access
      req.Headers["X-Custom-Header"] = "value"
      ```

      The helper methods (`CaseInsensitiveHeaderLookup` and `CaseInsensitiveQueryLookup`) ensure your plugin works correctly regardless of how the client sends header/query parameter names.
    </Note>

    <Warning>
      These functions are **only called** when using `bifrost-http`. They are **not invoked** when using Bifrost as a Go SDK.
    </Warning>
  </Tab>

  <Tab title="v1.4.x">
    #### `HTTPTransportPreHook(ctx, req)`

    **HTTP transport only.** Intercepts requests BEFORE they enter Bifrost core. Use this to:

    * Modify request headers, body, or query params in-place
    * Short-circuit with a custom response
    * Store values in `BifrostContext` for use in other hooks
    * Works with both native .so and WASM plugins

    Key points:

    * Receives serializable `*HTTPRequest` (not raw fasthttp)
    * Modify `req.Headers`, `req.Body`, `req.Query` directly
    * Return `(nil, nil)` to continue to next plugin/handler
    * Return `(*HTTPResponse, nil)` to short-circuit with response
    * Return `(nil, error)` to short-circuit with error

    #### `HTTPTransportPostHook(ctx, req, resp)`

    **HTTP transport only.** Intercepts responses AFTER they exit Bifrost core. Use this to:

## Understanding Each Function (cont. 6)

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

    <Warning>
      These functions are **only called** when using `bifrost-http`. They are **not invoked** when using Bifrost as a Go SDK.
    </Warning>
  </Tab>

  <Tab title="v1.3.x">
    #### `TransportInterceptor(...)`

    **HTTP transport only.** Called before requests enter Bifrost core. Use this to:

    * Add or modify HTTP headers
    * Transform request body
    * Implement authentication at the transport layer
