---
title: "Adaptive Routing: Choosing each setting (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adaptive Routing: Choosing each setting (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-5.md
---

# Adaptive Routing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adaptive Routing: Choosing each setting (cont. 1).

## Choosing each setting (cont. 1)

Moves a request whose named provider is failing for its model, and keeps the failing provider as its last fallback. It reacts only to a provider that is failing on every key it could use; a degraded or recovering provider keeps its requests. See [how a redirect works](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md).

* Turn it on when named traffic should not spend its first attempt on a provider that is down. With it off, the dashboard counts these requests as kept on a failing provider, and their incident points here.
* Redirect To: Best healthy provider moves the request to another healthy provider for the same model. Use this by default.
* Redirect To: The request's own fallbacks moves it to the first of its own fallbacks that is not failing, which can be another model or a specific key. Use this when the fallbacks say what should happen next, such as stepping down to a smaller model.
* Leave it off for strictly pinned traffic, and for traffic that sends its own key: a [direct key](https://docs.getbifrost.ai/providers/request-options.md#direct-api-key) goes to whichever provider the request is moved to.

When no other provider can take the request, because the virtual key allows no other or none serves the model, the request stays on the named provider rather than failing.

#### Skip Failing Fallbacks

Drops providers that are failing for the model from a request's own fallbacks. It applies to requests that name no provider, and to named requests when Add Fallbacks When a Provider Is Named is on or the request was redirected.

* Turn it on when requests carry long fallback lists and you would rather not spend attempts on providers that are down.
* Leave it off if you want every configured fallback tried. Each node judges failures from its own traffic, and a skipped fallback is not tried for that request at all.

#### History

## Choosing each setting (cont. 2)

Record Routing History, History Retention (days) and Save Routing State Every (seconds) do not change routing. They decide what the [dashboard and incidents](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md) can show, and how often key health and held keys are saved so a restarted node can pick up where the cluster left off.

## Common setups

| Your traffic | Settings |
| - | - |
| Callers send bare model names | The defaults. Turn on Skip Failing Fallbacks if callers send their own fallbacks. |
| Callers, routing rules or virtual keys name providers | Add Fallbacks When a Provider Is Named on, Redirect Away from Failing Providers on, Redirect To set to Best healthy provider. Use The request's own fallbacks only when those fallbacks express intent, such as a smaller model or a specific key. |
| Strictly pinned traffic (compliance, data residency, direct keys) | Add Fallbacks When a Provider Is Named and Redirect Away from Failing Providers off. Restrict providers with [governance](https://docs.getbifrost.ai/features/governance/routing.md#providermodel-restrictions). |

## With other routing features

* [Routing rules](https://docs.getbifrost.ai/providers/routing-rules.md) run before adaptive routing. A rule that sets a provider makes the request named, its fallbacks become the request's own, and its key pin wins over the caller's.
* [Virtual keys](https://docs.getbifrost.ai/features/governance/routing.md) limit every provider adaptive routing picks or adds. Their weighted provider configs pick before adaptive routing, so that traffic is named.
* [Session affinity](https://docs.getbifrost.ai/providers/session-affinity.md#health-aware-invalidation-enterprise) runs after adaptive routing and can keep a session on its provider and key, but not on one that adaptive routing has failing or held on this node.
* [Retries and fallbacks](https://docs.getbifrost.ai/features/retries-and-fallbacks.md) run per attempt on the chain adaptive routing leaves, and decide which failures retry a key, rotate to another, or move to the next fallback.
