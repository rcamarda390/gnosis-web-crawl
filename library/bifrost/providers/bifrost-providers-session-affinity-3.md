---
title: "Session Affinity: Lifecycle of a binding (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: Lifecycle of a binding (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-2.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-4.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: Lifecycle of a binding (cont. 2).

## Lifecycle of a binding (cont. 2)

A [direct key](by-subject/bifrost/providers/bifrost-providers-request-options.md) is tried only on the first provider of the chain; fallback providers run on their configured keys. A fallback that served such a request therefore says nothing about where the caller's key works, and binding the session to it would send the caller's key to that provider first on the next request. When the first provider serves on the caller's key, the session binds that provider but no key: the caller's key is not one of the pool's, so a key binding naming it could never be followed.

A request refused by governance outright, because its credential is inactive or expired, or because the provider or model it asked for is not allowed, is refused before any routing engine builds a chain. Affinity never sees it, so the session keeps whatever binding it had. Revoking a session's access to the provider it is bound to therefore leaves that binding in the trail until it expires, even though no request can follow it. Narrowing access instead, so routing still offers some other provider, deletes the binding on the next request and rebinds the session to whatever serves it.

The TTL defaults to one hour and can be set per request with x-bf-session-ttl (a duration string such as 30m, or a number of seconds). Every served request that follows a binding refreshes it, so an active session does not expire mid-conversation.

When several requests of a brand-new session arrive in parallel, they can land on different providers or keys before any of them is served. The first one to be served writes the binding, the rest of that burst is already in flight, and every request after it follows the winner.

## How it fits with routing

Affinity runs after every routing engine has had its say, and again inside each provider attempt when a key is chosen:

1. The routing plugin evaluates routing rules and, for virtual keys with provider configs, load balances across the weighted providers.
2. Adaptive Routing (Enterprise) ranks the eligible providers by measured performance, and the circuit breaker (Enterprise) redirects a provider whose circuit is open.
3. The model catalog resolver fills in a provider for a bare model that nothing above resolved, with the other catalog providers as fallbacks.
4. Session affinity, provider level: the bound provider moves to the front of the chain if it is in it.
5. For each attempt, the key pool is built for the provider and filtered, then session affinity, key level reuses the bound key if it is in the pool.
6. Fallbacks run in the resulting order when an attempt fails.
