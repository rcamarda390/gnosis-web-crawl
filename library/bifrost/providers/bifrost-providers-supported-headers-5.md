---
title: "Request Options: Session Stickiness (Session ID)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Session Stickiness (Session ID)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-6.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Session Stickiness (Session ID).

## Session Stickiness (Session ID)

Context Key: BifrostContextKeySessionID
Header: x-bf-session-id
Type: string
Required: No

Keep a session on what served it before, so a conversation keeps hitting the same provider prompt cache. Affinity works at two levels:

* Provider: when routing offers more than one provider for what the caller asked for (virtual key weights, load balancing, model catalog candidates), the provider that last served the session is tried first, as long as routing still offers it. Routing decides which providers are allowed; the session only decides their order. A request that names its provider (openai/gpt-4o) is never reordered: the caller asked for that provider, so only the key level applies to it, even when a fallback served an earlier turn. Nor is one that pins one of the routed provider's keys with x-bf-api-key-id or x-bf-api-key, since that key exists only there.
* Key: within a provider, the key that last served the session is used while it stays eligible.

Bindings are written when a request is served, never when it fails, and are scoped to the virtual key and user the request is attributed to. A fallback that serves becomes the session's new home. Bindings live in the KV store for the session TTL, refreshed by every served request that followed them.

Retry and Fallback Behavior:

## Session Stickiness (Session ID) (cont. 1)

* Retries: A bound key is used for every retry of a request, including on a rate limit, until the provider rejects it outright (a rejected credential, exhausted quota, no model access, a retired model or a blocked region). The request then moves to another eligible key on the same provider, and the session rebinds to the key that serves. A session with no key binding yet rotates keys on rate limits like any other request, and the key that serves is the one that gets bound.
* Fallbacks: Fallback providers select keys freely. When a fallback serves, the session is rebound to that provider and its key, so the next request starts there. A request with a direct key is the exception: the fallback served on the gateway's keys, so only its key is bound and the next request follows the routing decision.
* Switch: x-bf-session-affinity: off turns affinity off for a request, at both levels; on is the default.
* Routing trail: Decisions the session made appear in the request's routing logs under the session-affinity engine, which is also listed among the routing engines used. The UI labels it Session.

The [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md) guide covers the full lifecycle of a binding, how affinity composes with each routing engine, and the health checks Bifrost Enterprise runs before following one.

Coding Harness Headers:

> [!NOTE]
>
> Coding-harness session header fallback is available in Bifrost v2.0.0 and above.

Coding harnesses already send a session identifier on every request under their own header name. When x-bf-session-id is absent, Bifrost adopts the first of these it finds, so pointing a harness at Bifrost gives you session stickiness and session-grouped traces with no configuration:
