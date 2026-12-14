---
title: "Routers: What works differently"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: What works differently."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-24.md
  - by-subject/bifrost/features/bifrost-features-routers-26.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: What works differently.

## What works differently

Check these before you switch; they are the places where a router does not behave like the rules it replaces.

* Routers always run after every routing rule. A complexity rule used to run at its own priority, and when it matched, lower-priority rules did not run. Once it is gone, those rules may now match first, and the router then picks up the request where they left it.
* No chaining. Routers have no chain_rule, and only the first matching router acts.
* No fall-through to the next router. A router that cannot classify a request, or has no model for its tier, keeps the request's model. A rule with no usable target let the next rule try.
* No streaming first-token deadline. Router targets have no ttft_timeout_ms, and a router that changes the provider or model drops the one a rule set.
* No key names on targets in config.json. Use the key's key_id. Fallbacks still accept provider_key_name.
* Requests in large payload mode skip routers. Rules applied to them before; routers do not classify them at all.
* Fallbacks are per target, not per rule, so each tier can have its own chain.
* Separate priorities. A router's priority only orders routers in the same scope.

## A router never takes requests

* Check the router is on: the Active switch, or routing.enabled.
* Check its scope: a team-scoped router only takes requests from that team's virtual keys and users.
* Check its condition against the request as the routing rules left it. A rule that changed the model or provider changes what model and provider read.
* Check for another router that matches first: a narrower scope, or a lower priority in the same scope.
* Requests in large payload mode skip routers.

## Requests reach the router but keep their model

The routing decision log says why. produced no tier means the classifier could not classify the request: see Which requests can be classified and the status checks below. has no model for tier means the tier has no target on Models.

## No tier is ever published (everything is skipped)

Decision model: check that its provider has an enabled key (or is keyless). The routing decision log records why a request got no tier (provider error, timeout, no user text, invalid answer, or an answer below decision.min_confidence). The status endpoint does not cover the decision model.

Semantic: check the router's status:

* disabled: set an embedding provider and model with an enabled key.
* warming: phrases are still being embedded. If serving_previous is true, the last good generation keeps serving.
* failed: check the server logs for the provider or vector-store error, fix it, and retry the warmup.

If Semantic is ready but some requests still get no tier, add a fallback. A session may still reuse its tier when the classifier produces none.

LLM: check llm.state on the status endpoint. If it is ready but requests show skipped, the model may be slower than llm.timeout.

## Saving the routing is refused

* 409: another router in the same scope has that priority. Pick another one.
* 400 for the condition: it does not compile, or it uses complexity_tier.
* 400 for the scope: the team, customer, or virtual key does not exist.
