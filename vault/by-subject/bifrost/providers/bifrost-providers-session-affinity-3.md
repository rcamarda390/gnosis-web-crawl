---
title: "Session Affinity: How it fits with routing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Session Affinity: How it fits with routing."
relates_to: ["bifrost-providers-session-affinity", "bifrost-providers-session-affinity-2", "bifrost-providers-session-affinity-4"]
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Session Affinity: How it fits with routing.

## How it fits with routing

Affinity runs after every routing engine has had its say, and again inside each provider attempt when a key is chosen:

1. Governance evaluates routing rules and, for virtual keys with provider configs, load balances across the weighted providers.
2. Adaptive Load Balancing (Enterprise) ranks the eligible providers by measured performance.
3. The model catalog resolver fills in a provider for a bare model that nothing above resolved, with the other catalog providers as fallbacks.
4. **Session affinity, provider level**: the bound provider moves to the front of the chain if it is in it.
5. For each attempt, the key pool is built for the provider and filtered, then **session affinity, key level** reuses the bound key if it is in the pool.
6. Fallbacks run in the resulting order when an attempt fails.

## How it fits with routing (cont. 1)

| Routing engine | What it decides | What the session changes |
| - | - | - |
| Routing rules | A target and optional fallbacks per matching request | If the rule lists fallbacks, the session's provider is moved first among them. A rule that picks one weighted target and lists no fallbacks leaves a one-provider chain, so there is nothing to reorder and the weights are rolled on every request. |
| Virtual key load balancing | A weighted random provider, with the other weighted providers as fallbacks | After the first served request the session skips the dice and goes to its provider, for as long as budgets, rate limits, and model allowances keep that provider in the chain. |
| Adaptive Load Balancing (Enterprise) | The best-scoring healthy provider, with the healthy rest as fallbacks | The session's provider comes first while the load balancer still offers it. A provider the load balancer marks as failed is dropped, see [Health-aware invalidation](#health-aware-invalidation-enterprise). |
| Model catalog | Any provider whose catalog lists the model, when nothing else picked one | The session's provider comes first among the catalog candidates. |
| Circuit breaker (Enterprise) | Which keys are held back from the pool | A bound key that the circuit breaker removes from the pool loses its binding; a key is picked normally. |
| Complexity Router | The complexity tier a routing rule can match on | Independent. The router keeps the tier stable per session; affinity keeps the provider and key stable. Both use the same session identity and neither reads the other's state. |

## How it fits with routing (cont. 2)

| Routing engine | What it decides | What the session changes |
| - | - | - |
| Fallbacks and retries | Which provider to try next, and how often to retry | Fallback attempts pick their keys freely unless the rule pinned a key for that entry. A pin belongs to the provider it was decided for, so when the session moves that provider elsewhere in the chain the pin moves with it. Retries of one attempt reuse the bound key. Whatever finally serves becomes the session's new binding at both levels. |
