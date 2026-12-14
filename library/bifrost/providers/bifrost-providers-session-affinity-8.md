---
title: "Session Affinity: Limits to know"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: Limits to know."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-7.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: Limits to know.

## Limits to know

* Explicit providers get no provider stickiness. openai/gpt-4o is honoured as written. Use a bare model name and let routing offer several providers if you want the session to choose among them.
* A direct key goes to whichever provider comes first. With a bare model, routing and the session's binding decide which provider that is, and neither knows which provider the caller's key is for. Name the provider (openai/gpt-4o) so the session never moves the request away from it.
* Weighted routing-rule targets with no fallbacks are rolled on every request. Add fallbacks to the rule if the session should stick to the target that served it.
* A bound key is used for every retry. A session with a key binding does not rotate keys on a rate limit; the retry policy runs on the bound key. A key the provider rejects outright (a rejected credential, exhausted quota, no model access, a retired model or a blocked region) moves the request to a sibling key, and the session rebinds there. A session with no key binding yet rotates like any other request.
* A new session's first parallel burst scatters once. Requests already in flight when the first one is served keep the provider and key they were given.
* Health checks are node-local (Enterprise). A binding is refused where a node has seen the failure. A node that has not seen it follows the binding until the request fails or its own load balancer catches up. Keys held because the provider refused them are shared with every node, so this lag applies to error rates, not to refusals.
* A node that joins the cluster starts with an empty binding store. It receives bindings written after it joined. A session that lands on it before then is treated as new, rebinds there, and that binding replicates to the other nodes.
* Realtime and WebSocket Responses key selection reads but never writes. These connection paths reuse a key bound by earlier requests of the session, but they do not create or refresh a binding themselves.

## Limits to know (cont. 1)

* The switch is per request. There is no configuration that turns affinity off for a deployment; send x-bf-session-affinity: off on the requests that should not take part.

## Next Steps

* [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) - Every session header, the coding-harness header list, and the Go SDK context keys
* [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md) - How governance, Adaptive Load Balancing, and the model catalog build the chain affinity reorders
* [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md): the health signals Enterprise affinity checks before following a binding
* [Circuit Breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md) - Key-level sub-circuits that take a bound key out of the pool
* [Routers](by-subject/bifrost/features/bifrost-features-routers.md) - Session-stable complexity tiers that compose with affinity
