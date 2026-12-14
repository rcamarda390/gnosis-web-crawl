---
title: "Session Affinity: How it fits with routing (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: How it fits with routing (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-3.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-5.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: How it fits with routing (cont. 1).

## How it fits with routing (cont. 1)

| Routing engine | What it decides | What the session changes |
| - | - | - |
| Routing rules | A target and optional fallbacks per matching request | If the rule lists fallbacks, the session's provider is moved first among them. A rule that picks one weighted target and lists no fallbacks leaves a one-provider chain, so there is nothing to reorder and the weights are rolled on every request. |
| Virtual key load balancing | A weighted random provider, with the other weighted providers as fallbacks | After the first served request the session skips the dice and goes to its provider, for as long as budgets, rate limits, and model allowances keep that provider in the chain. |
| Adaptive Load Balancing (Enterprise) | The best-scoring healthy provider, with the healthy rest as fallbacks | The session's provider comes first while the load balancer still offers it. A provider the load balancer marks as failed is dropped, see Health-aware invalidation. |
| Model catalog | Any provider whose catalog lists the model, when nothing else picked one | The session's provider comes first among the catalog candidates. |
| Circuit breaker (Enterprise) | Which keys are held back from the pool | A bound key that the circuit breaker removes from the pool loses its binding; a key is picked normally. |
| Routers and the Complexity Router | The complexity tier, and for a router the tier's model | Independent. Session-aware routing keeps the tier stable per session; affinity keeps the provider and key stable. Both use the same session identity and neither reads the other's state. |

## How it fits with routing (cont. 2)

| Routing engine | What it decides | What the session changes |
| - | - | - |
| Fallbacks and retries | Which provider to try next, and how often to retry | Fallback attempts pick their keys freely unless the rule pinned a key for that entry. A pin belongs to the provider it was decided for, so when the session moves that provider elsewhere in the chain the pin moves with it. Retries of one attempt reuse the bound key until the provider rejects it outright, then move to a sibling key, which becomes the binding. Whatever finally serves becomes the session's new binding at both levels, except that a fallback serving a request with a direct key binds only its key, a request that names its provider writes no provider binding, and a pinned serve does not replace an existing binding. |

## Health-aware invalidation (Enterprise)

> [!NOTE]
>
> Enterprise Feature: Health-aware invalidation is part of Bifrost
> Enterprise. [Contact us](https://www.getmaxim.ai/bifrost/enterprise) to enable
> it.

Without health signals, a session follows its binding until the request actually fails. Bifrost Enterprise checks the binding against what this node's Adaptive Load Balancer and circuit breaker know before following it:

* Provider level: if the load balancer marks the bound provider as failed for the requested model on this node (every key in that direction has failed), the binding is dropped and the routing decision stands. The next served request rebinds the session.
* Key level: if the load balancer marks the bound key's route as failed on this node, holds the key because the provider refused it (see [Held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md)), or the circuit breaker holds the key back, the binding is dropped and a key is picked normally. The next served request rebinds the session to the key that served it.

Bindings live in the shared KV store and replicate across the cluster, while health is measured per node. A node that sees a provider failing drops the binding for every node. A node that has not observed the failure yet still follows the binding until its own load balancer marks the route as failed or the request fails there. A key held because the provider refused it is the exception: the hold reaches every node, so each one drops the binding before sending the key another request.
