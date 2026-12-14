---
title: "Writing Go Plugins: Understanding Each Function (cont. 4)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 4)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-7.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-9.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 4).

## Understanding Each Function (cont. 4)

* Same pricing resolution as CalculateCost - tiers, batch/priority/flex/fast rates, cache rates, the fallback chain and pricing overrides all apply; the two never disagree on the total
* Returns nil when no catalog is configured or the response has no billable usage - always nil-check, and nil-check each *Details pointer too, since a side with no cost carries no details
* Fresh copy - the returned value belongs to you; mutating it never touches the response the client receives
* Cache costs live on the input side - CachedReadCost and CachedWriteCost sit under InputCostDetails, mirroring PromptTokensDetails.CachedReadTokens / CachedWriteTokens on the usage object
* Provider-priced responses - when a provider reports its own cost, the breakdown is whatever the provider supplied; treat a zero side as "not itemised", not as free

> [!WARNING]
>
> The same rule as CalculateCost applies: call it synchronously inside your hook and close over the result if you need it in a goroutine.

> [!NOTE]
>
> All three methods are inert rather than fatal when no model catalog is wired - GetModelInfo returns nil, CalculateCost returns 0 and CalculateCostBreakdown returns nil. This keeps plugins portable between the Bifrost HTTP gateway, which always configures a catalog, and Go SDK embeddings of core, which may not.

## Understanding Each Function (cont. 5)

> [tab] v1.5.x+
>
> #### HTTPTransportPreAuthHook(ctx, req) <sup>v2.0+</sup>
>
> HTTP transport only. Intercepts requests BEFORE the transport authenticates them, so anything this
> hook changes is what authentication sees. Implement it only when the plugin's job is to supply or
> translate a credential:
>
> * Derive a virtual key from an upstream identity header
> * Rewrite or normalise an Authorization header before it is validated
> * Reject a request outright with a custom response
> * Native .so plugins join the phase by exporting an HTTPTransportPreAuthHook symbol
>
> Key points:
>
> * Receives serializable *HTTPRequest (not raw fasthttp)
> * Carries the same request shape as HTTPTransportPreHook - headers, query, path params and body - and the same mutations apply, so a hook can move between the two phases by renaming
> * Modifying req.Method or req.Path fails the request with 409
> * Return (nil, nil) to continue to authentication, request modifications applied
> * Return (*HTTPResponse, nil) to short-circuit with response
> * Return (nil, error) to short-circuit with error
> * No post-hook counterpart: HTTPTransportPostHook pairs with HTTPTransportPreHook, and a request rejected by authentication runs neither
>
> #### HTTPTransportPreHook(ctx, req)
>
> HTTP transport only. Intercepts requests BEFORE they enter Bifrost core and AFTER the transport has
> authenticated them, so the resolved caller identity is already on ctx. Use this to:
>
> * Modify request headers, body, or query params in-place
>
> * Short-circuit with a custom response
>
> * Store values in BifrostContext for use in other hooks
>
> * Works with both native .so and WASM plugins
>
> > [!WARNING]
> >
> > Changed in v2.0. This hook used to run before authentication. A credential written here is now set
> > too late to be authenticated against - move that work to HTTPTransportPreAuthHook. Nothing errors
