---
title: "Writing Go Plugins: Understanding Each Function (cont. 8)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 8)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-9.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-11.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 8).

## Understanding Each Function (cont. 8)

> [tab] v1.4.x
>
> #### HTTPTransportPreHook(ctx, req)
>
> HTTP transport only. Intercepts requests BEFORE they enter Bifrost core. Use this to:
>
> * Modify request headers, body, or query params in-place
> * Short-circuit with a custom response
> * Store values in BifrostContext for use in other hooks
> * Works with both native .so and WASM plugins
>
> Key points:
>
> * Receives serializable *HTTPRequest (not raw fasthttp)
> * Modify req.Headers, req.Body, req.Query directly
> * Return (nil, nil) to continue to next plugin/handler
> * Return (*HTTPResponse, nil) to short-circuit with response
> * Return (nil, error) to short-circuit with error
>
> #### HTTPTransportPostHook(ctx, req, resp)
>
> HTTP transport only. Intercepts responses AFTER they exit Bifrost core. Use this to:
>
> * Modify response headers or body in-place
> * Log or monitor response data
> * Access context values set in pre-hook
> * Called in reverse order of pre-hooks
>
> Key points:
>
> * Receives both *HTTPRequest and *HTTPResponse
> * Modify resp.Headers, resp.Body, resp.StatusCode directly
> * Return nil to continue to next plugin/handler
> * Return error to short-circuit with error and skip remaining post-hooks
> * NOT called for streaming responses - use HTTPTransportStreamChunkHook instead
>
> #### HTTPTransportStreamChunkHook(ctx, req, chunk)
>
> HTTP transport only. Intercepts streaming response chunks BEFORE they're written to the client. Use this to:
>
> * Modify streaming chunks in real-time
> * Filter/skip specific chunks
> * Log or monitor streaming data
> * Called in reverse order of pre-hooks
>
> Key points:
>
> * Receives a *schemas.BifrostStreamChunk typed struct (not raw bytes)
>
> * The struct contains one non-nil field based on the response type (chat, text completion, responses, speech, transcription, image generation, or error)
>
> * Return (chunk, nil) to pass through unchanged
>
> * Return (nil, nil) to skip/filter the chunk entirely
>

## Understanding Each Function (cont. 9)

> * Return (modifiedChunk, nil) to return a modified chunk
>
> * Return (nil, error) to send error to client and stop streaming
>
> > [!WARNING]
> >
> > HTTPTransportPostHook is NOT called for streaming responses. Use HTTPTransportStreamChunkHook to intercept streaming data.
>
> > [!WARNING]
> >
> > These functions are only called when using bifrost-http. They are not invoked when using Bifrost as a Go SDK.

> [tab] v1.3.x
>
> #### TransportInterceptor(...)
>
> HTTP transport only. Called before requests enter Bifrost core. Use this to:
>
> * Add or modify HTTP headers
>
> * Transform request body
>
> * Implement authentication at the transport layer
>
> > [!WARNING]
> >
> > This function is only called when using bifrost-http. It's not invoked when using Bifrost as a Go SDK.

#### PreRequestHook(...) <sup>v1.6.x+</sup>

Called once per top-level request, before any provider call and before PreLLMHook. This is the routing phase: it's where plugins decide which provider, model, and fallbacks the request should be sent to.

Use this for:

* Routing decisions: governance rules, virtual-key load balancing, geo/tier routing
* Provider resolution: filling in req.Provider for unprefixed model names (the built-in model-catalog-resolver does this as the last routing layer)
* Fallback chain construction: populating req.Fallbacks based on policy

Why a separate hook from PreLLMHook:

| Aspect | PreRequestHook | PreLLMHook |
| - | - | - |
| Runs | Once per request | Once per provider attempt (re-runs on each fallback) |
| Provider/Model mutations | Commit and propagate to every attempt | No-op for Provider/Model (overwritten by core) |
| Use for | Routing decisions | Request transforms, caching, validation |
| Short-circuit | No | Yes (can return a synthetic response) |
| Error semantics | Non-blocking (logged, pipeline continues) | Non-blocking (logged, pipeline continues) |

Routing Example:
