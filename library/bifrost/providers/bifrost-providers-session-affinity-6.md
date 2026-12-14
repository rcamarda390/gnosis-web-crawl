---
title: "Session Affinity: Seeing what the session did (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: Seeing what the session did (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-5.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-7.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: Seeing what the session did (cont. 1).

## Seeing what the session did (cont. 1)

| Trail entry | Meaning |
| - | - |
| Session stays on azure/gpt-4o for gpt-4o; routing proposed openai/gpt-4o | The bound route was moved ahead of the one routing put first. |
| Session stays on azure/gpt-4o for gpt-4o, which routing also proposed | The bound route was already first, so the chain was left as it is. |
| Session reused key prod-eu-2 for azure/gpt-4o | The bound key was used instead of running key selection. |
| Session was last served by azure/gpt-4o for gpt-4o, which this request cannot use, so the routing decision stands and the session rebinds on its next served request | Routing no longer offers the bound route, provider and model together, so the binding was deleted. |
| Session moved the request from vertex to anthropic, so a key is picked normally there; the key pinned for vertex applies if vertex is tried as a fallback | The session promoted another provider; the routing rule's pin stayed with the provider it was set for, now a fallback entry. |
| Request pins the caller's key on vertex, so the session keeps the routing decision for claude-opus-4-8 | The caller pinned one of the routed provider's keys, so the chain was left as routing built it. |
| The key this session followed for azure/gpt-4o failed, so the session forgets it and a key is picked normally next time | The request followed the key binding and did not serve on it, so the binding was deleted. |
| The provider this session followed for gpt-4o failed, so the session forgets it and the next request follows the routing decision | The request followed the route binding and failed outright, so the binding was deleted. |
| Fallback openai/gpt-4o served gpt-4o without the caller's own key, so the session does not bind to it and the next request follows the routing decision | The request carried a direct key and a fallback served it on the gateway's keys, so no provider binding was written and any binding the request followed was deleted. |

## Seeing what the session did (cont. 2)

| Trail entry | Meaning |
| - | - |
| The key this session last used for azure/gpt-4o is no longer eligible, so one is being picked | The bound key left the pool, so the binding was deleted. |
| Request carries a session but asked not to follow it, so the routing decision stands for gpt-4o | The request sent x-bf-session-affinity: off, so no binding was read or written. |
| Session was last served by azure for gpt-4o, which is failing on this node, so the routing decision stands | Enterprise only: the load balancer marks the provider as failed here, so the binding was dropped. |
| The key this session last used for azure/gpt-4o is held back by the circuit breaker on this node, so one is being picked | Enterprise only: the circuit breaker removed the bound key from the pool, so the binding was dropped. |

The last two entries are emitted only by Bifrost Enterprise; an open-source deployment never writes them, because it follows a binding until the request itself fails, and only then forgets it, which the two entries before them record.

Both levels record every binding they follow, whether or not it changed the outcome, so a session that agrees with routing is distinguishable in the trail from one that was never consulted.

In OpenTelemetry, the trace's root span carries the session ID as the session.id attribute, and the group_traces_by_session setting puts a whole session into one trace. See [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md).
