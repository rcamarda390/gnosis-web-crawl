---
title: "Writing Go Plugins: Understanding Each Function (cont. 6)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 6)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-8.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-10.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 6).

## Understanding Each Function (cont. 6)

> > either way: where authentication rejects the request this hook never runs, and where it permits the
> > request the hook runs and its header still reaches components downstream of it.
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
> * Do not use it to set streaming response headers; those may already be committed by the time deferred streaming post-processing runs
>
> #### HTTPTransportResponseHeadersHook(ctx, req, resp)
>
> HTTP transport only. Runs once at the last safe point before response headers are committed. It works for both buffered and streaming responses and executes in reverse plugin registration order.
>
> Key points:
>
> * Receives *HTTPRequest and body-free *HTTPResponseMetadata
> * resp.StatusCode is informational; use resp.SetHeader, resp.Header, and resp.DeleteHeader to modify headers
> * Content-Length, Transfer-Encoding, and Connection remain controlled by the transport
> * The metadata is pooled; do not retain it after the hook returns
> * For native .so plugins, exporting this symbol is optional and older binaries continue to load
> * Direct Go implementations of schemas.HTTPTransportPlugin must implement the method; return nil for a no-op
>

## Understanding Each Function (cont. 7)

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
> * Return (modifiedChunk, nil) to return a modified chunk
>
> * Return (nil, error) to send error to client and stop streaming
>
> > [!WARNING]
> >
> > Use HTTPTransportResponseHeadersHook for streaming headers and HTTPTransportStreamChunkHook for streaming payload data. A chunk hook runs after the HTTP headers have already been committed.
>
> > [!NOTE]
> >
> > Header and Query Parameter Lookups: Use the case-insensitive helper methods for reading headers and query parameters:
> >
> > ```go theme={null}
> > // ✅ Correct - use helper methods for case-insensitive lookup
> > contentType := req.CaseInsensitiveHeaderLookup("Content-Type")
> > apiKey := req.CaseInsensitiveQueryLookup("api_key")
> >
> > // Also works with any casing
> > contentType := req.CaseInsensitiveHeaderLookup("content-type")
> > contentType := req.CaseInsensitiveHeaderLookup("CONTENT-TYPE")
> >
> > // For setting headers, use direct map access
> > req.Headers["X-Custom-Header"] = "value"
> > ```
> >
> > The helper methods (CaseInsensitiveHeaderLookup and CaseInsensitiveQueryLookup) ensure your plugin works correctly regardless of how the client sends header/query parameter names.
>
> > [!WARNING]
> >
> > These functions are only called when using bifrost-http. They are not invoked when using Bifrost as a Go SDK.
