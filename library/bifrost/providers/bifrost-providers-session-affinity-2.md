---
title: "Session Affinity: Key level"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: Key level."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-3.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: Key level.

## Key level

Within the provider that serves the request, the key that last served the session for that provider and model is used again while it stays in the eligible pool. The pool is what key selection would otherwise choose from: the keys enabled for the provider that allow the model.

A provider with a single key has nothing to choose, so its key binding is not followed, but it is checked: a binding to a key that has left the pool is deleted, and the next served request binds the remaining key, so the removed key coming back does not take the session with it. The first request the provider serves writes a binding, and later requests it serves as the primary leave it as it is; a request it serves as a fallback rewrites it and restarts its TTL, as a fallback does on any provider. If a second key is added to the provider, a session bound before that keeps its first key while that key stays eligible, and each request served on it restarts the TTL, so the binding lasts until the session goes quiet for the TTL; new sessions pick between both keys.

A key that leaves the pool, because it was disabled, removed, or stopped allowing the model, loses its binding and a key is picked normally.

## Lifecycle of a binding

Bindings are written only when a request is served. A failed request writes nothing, so a session is never bound to a provider or key that did not deliver.

## Lifecycle of a binding (cont. 1)

| Event | Provider binding | Key binding |
| - | - | - |
| First served request of the session | Written to the provider that served | Written to the key that served |
| Served request that followed the binding | TTL refreshed | TTL refreshed |
| Served by a fallback provider | Moved to the fallback provider | The key the primary followed is deleted; moved to the key the fallback used |
| Served by a fallback provider, the request carried a direct key | Not written; a binding the request followed is deleted, and the next request follows the routing decision | Moved to the key the fallback used |
| Bound key rejected outright (credential, quota, model access, retired model, region), a sibling key on the same provider served | TTL refreshed | Moved to the sibling key that served |
| Served by the first provider on the caller's direct key | Written or refreshed (bare model only) | Not written |
| Served on a pinned key (x-bf-api-key-id, x-bf-api-key, or a routing-rule pin) | Written only if none exists (bare model only) | Written only if none exists; an existing binding is neither replaced nor refreshed |
| Failed after following the binding | Deleted, the next request follows the routing decision | Deleted, a key is picked normally on the next request |
| Cancelled by the caller after following the binding | Unchanged, the failure is not the provider's | Unchanged |
| Request failed on every attempt without following a binding | Untouched | Untouched |
| Request refused by governance before routing | Untouched | Untouched |
| Bound route not in the chain routing built (provider and model) | Deleted, the routing decision stands, the next served request rebinds | Unchanged |
| Bound key not in the eligible pool | Unchanged | Deleted, a key is picked normally, the next served request rebinds |
| TTL expires with no served request | Gone | Gone |
| Request sent with x-bf-session-affinity: off | Neither read nor written | Neither read nor written |
