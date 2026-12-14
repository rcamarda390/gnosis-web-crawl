---
title: "Routers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers-2.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers.

> Classify each request by complexity and send each tier to its own model, with as many routers as your traffic needs.

> [!NOTE]
>
> Coming from the Complexity Router? It is deprecated and will be replaced by Routers in Bifrost v3.0.0. Your current setup keeps working until then, and v3.0.0 will migrate it to routers. We recommend moving to Routers for both existing and new setups; see Moving from the Complexity Router.

## Overview

A router sends each request to a model that fits how hard the request is. It has three parts:

* Classifier: gives the request a Simple, Medium, or Complex tier. Choose a decision model, semantic reference phrases, or an LLM classifier.
* Models: the model each tier sends requests to. A tier can split traffic across several weighted models, each with its own API key and fallbacks.
* Routing: which requests the router takes: a scope (global, a team, a customer, a virtual key, or a user), a priority, an optional CEL condition, and an on/off switch.

You can run several routers side by side. For example, a support router can use a decision model and cheap models for the Simple and Medium tiers, while a router for your engineering team uses semantic phrases written from real coding prompts and a frontier model for Complex. Each router keeps its own classifier settings, models, session state, and traffic figures.

A router needs no routing rules. Once it is on, it classifies the requests its routing matches and sends each one to its tier's model, with no changes to your application.

## How a request is routed

1. Routing rules run first. A router picks up the request as the [routing rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md) left it, including any provider or model a rule changed.
2. Routers are tried in scope order: virtual key, user, team, customer, then global. Within a scope, a lower priority is tried first. Only routers that are on are tried.
3. The first router whose condition holds takes the request. No other router is tried, whatever happens next.
4. The router classifies the request with its classifier. Each router classifies a request at most once.
5. The router sends it to the tier's model. When the tier has several models, one is picked by weight.
6. The virtual key's provider allowlist and load balancing run last, on the model the router chose.

When the router moves the request to its tier's model:

* Provider and model. The target's provider and model replace the request's. A target that leaves one of them empty keeps the request's value.
* API key. A target that pins a key pins it. A key a routing rule pinned is cleared when the router moves the request to another provider, since that key belongs to the old provider.
* Fallbacks. A target's fallbacks replace the request's fallback chain. A target without fallbacks keeps the chain the request already had (the routing rule's, or the caller's). A fallback written as provider/ uses the model the router received.

The request keeps the model it already had when:

* No router's routing matches it.
* The router cannot classify it (the classifier is not ready, fails, times out, finds no confident match, or the request has no user text). See Which requests can be classified.
* The router's tier has no model.

The routing decision log records which of these happened.

## How a request is routed (cont. 1)

> [!NOTE]
>
> Routers do not set the complexity_tier variable that routing rules read. Rules that use complexity_tier still get it from the deprecated Complexity Router. To have a router handle them instead, see Moving from the Complexity Router.
