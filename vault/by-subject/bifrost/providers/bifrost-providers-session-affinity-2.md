---
title: "Session Affinity: Two levels of affinity"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Session Affinity: Two levels of affinity."
relates_to: ["bifrost-providers-session-affinity", "bifrost-providers-session-affinity-3"]
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Session Affinity: Two levels of affinity.

## Two levels of affinity

### Provider level

When the caller asks for a bare model (`gpt-4o`) and routing offers more than one provider for it, the route that last served the session, provider and model together, is tried first, as long as routing still offers that exact route. A chain that offers the same provider on a different model does not offer it: the binding is dropped and the routing decision stands. Routing engines build the chain of providers; affinity reorders that chain, and nothing else. A provider that routing excluded, for budget, rate limits, model allowance, or health, is never brought back by a session.

The binding is keyed by what the caller asked for, so a session that asks for `gpt-4o` and later for `gpt-4o-mini` holds one binding per model.

<Note>
  A request that names its provider (`openai/gpt-4o`) is never reordered and writes no provider binding. The caller asked for that provider, so only the key level applies, even when a fallback served an earlier turn of the same session.
</Note>

### Key level

Within the provider that serves the request, the key that last served the session for that provider and model is used again while it stays in the eligible pool. The pool is what key selection would otherwise choose from: the keys enabled for the provider that allow the model. A provider with a single key has nothing to choose, so the key level is skipped.

A key that leaves the pool, because it was disabled, removed, or stopped allowing the model, loses its binding and a key is picked normally.

## Lifecycle of a binding

Bindings are written only when a request is served. A failed request writes nothing, so a session is never bound to a provider or key that did not deliver.

| Event | Provider binding | Key binding |
| - | - | - |
| First served request of the session | Written to the provider that served | Written to the key that served |
| Served request that followed the binding | TTL refreshed | TTL refreshed |
| Served by a fallback provider | Moved to the fallback provider | The key the primary followed is deleted; moved to the key the fallback used |
| Failed after following the binding | Deleted, the next request follows the routing decision | Deleted, a key is picked normally on the next request |
| Cancelled by the caller after following the binding | Unchanged, the failure is not the provider's | Unchanged |
| Request failed on every attempt | Untouched | Untouched |
| Request refused by governance before routing | Untouched | Untouched |
| Bound route not in the chain routing built (provider and model) | Deleted, the routing decision stands, the next served request rebinds | Unchanged |
| Bound key not in the eligible pool | Unchanged | Deleted, a key is picked normally, the next served request rebinds |
| TTL expires with no served request | Gone | Gone |
| Request sent with `x-bf-session-affinity: off` | Neither read nor written | Neither read nor written |

A request refused by governance outright, because its credential is inactive or expired, or because the provider or model it asked for is not allowed, is refused before any routing engine builds a chain. Affinity never sees it, so the session keeps whatever binding it had. Revoking a session's access to the provider it is bound to therefore leaves that binding in the trail until it expires, even though no request can follow it. Narrowing access instead, so routing still offers some other provider, deletes the binding on the next request and rebinds the session to whatever serves it.

## Lifecycle of a binding (cont. 1)

The TTL defaults to one hour and can be set per request with `x-bf-session-ttl` (a duration string such as `30m`, or a number of seconds). Every served request that follows a binding refreshes it, so an active session does not expire mid-conversation.

When several requests of a brand-new session arrive in parallel, they can land on different providers or keys before any of them is served. The first one to be served writes the binding, the rest of that burst is already in flight, and every request after it follows the winner.
