---
title: "Adaptive Routing: Which requests name a provider"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adaptive Routing: Which requests name a provider."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-4.md
---

# Adaptive Routing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adaptive Routing: Which requests name a provider.

## Which requests name a provider

Several settings only matter for requests that already name a provider when they reach adaptive routing. A request names its provider when:

* the caller sends provider/model,
* a [routing rule](https://docs.getbifrost.ai/providers/routing-rules.md) sets a provider, or
* the [virtual key's weighted provider configs](https://docs.getbifrost.ai/features/governance/routing.md#weighted-load-balancing) pick one.

By default adaptive routing keeps a named request's provider and fallbacks as they are and only picks the key. Requests that name no provider get the healthiest provider with the other healthy ones as fallbacks. For the order in which every routing layer runs, see [Provider Routing](https://docs.getbifrost.ai/providers/provider-routing.md#how-governance-and-load-balancing-interact).

## Choosing each setting

#### Adaptive Provider Selection

Picks the provider for requests that name none, and is what allows the three switches for named requests to act at all.

* Keep it on in almost every deployment.
* Turn it off only to stop adaptive routing from choosing or changing providers, for example while you debug another routing layer. Requests keep the provider and fallbacks they arrive with, and a request with no provider goes to the [model catalog's default pick](https://docs.getbifrost.ai/providers/provider-routing.md#default-provider-resolution), which does not look at health. Health is still measured and refused keys are still held, so turning it back on picks up where it left off.

#### Adaptive Key Selection

Picks the key on a provider from live health, latency and load. While it is on, the [weights set on keys](https://docs.getbifrost.ai/features/keys-management.md#weighted-load-balancing) are not used; to take a key out of rotation, disable it.

* Keep it on unless your key weights must decide the split, for example to divide traffic by contract.
* With it off, keys are picked by their weights. Held keys are still skipped, but a key that keeps failing is no longer avoided.
* Neither mode applies to a key the request pins, a key the caller sends, or a provider with one key. Those are used as given; see [API key selection](https://docs.getbifrost.ai/providers/request-options.md#api-key-selection).

#### Add Fallbacks When a Provider Is Named

Gives a named request the healthy providers for its model as fallbacks, after its own. Requests that name no provider always get them, so this setting changes nothing for them.

* Turn it on when callers, routing rules or virtual keys name providers and you want those requests to fail over instead of failing.
* Leave it off when a named request must only reach the providers it lists, for example for data residency or a contract.

#### Redirect Away from Failing Providers and Redirect To
