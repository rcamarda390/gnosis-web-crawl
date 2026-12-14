---
title: "Routers: Requests landing in the wrong tier"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Requests landing in the wrong tier."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-25.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Requests landing in the wrong tier.

## Requests landing in the wrong tier

Semantic: read the matched phrase and similarity in the routing decision log. Add phrases like your real traffic to the right tier, or remove the phrase that keeps winning. If everything lands in one tier, check that the lists are balanced in length and style (see Reference phrases). If min_similarity is above 0, genuine matches can fall under it; the log records the nearest phrase and its score. To find these gaps across all your traffic at once, turn on phrase suggestions.

Decision model: if session routing is on, first check whether complexity_mechanism: session kept an earlier, higher tier. Then filter the router's logs by complexity_mechanism=decision and collect a few misrouted requests. A low confidence usually means two tiers' guidance both fit. Fix it in the tier guidance, at the boundary between the two tiers involved:

* Add an example that looks like the misrouted request to the tier it belongs in. This is the most direct fix.
* If a whole class of requests is misrouted, add or sharpen a signal that describes what the work requires, and make sure the neighbouring tier has no signal that also fits.
* Change a definition only when the tier itself means something different for you than the default does.

Classify tests the router as it is served, so save a fix before checking it.

## A suggestion run is refused or fails

* 409 phrase suggestions are not set up: the router has no suggestions block. Add one; enabled can stay false to run only on demand.
* 409 while another run is queued or running. Wait for it, or cancel it.
* 503: no shared vector store is configured (Chromem does not count), or the router's phrases are not serving yet. Check the router's status.
* 400 for the window: it is not a duration like 24h or 7d, or it is longer than lookback_days.
* The run is accepted but fails: usually no suggestion model is set, or its provider has no enabled key. The run's error is on GET .../suggestions/runs and on the run card.
* The run succeeds with no suggestions: too little traffic in the window for a group to reach min_cluster_requests, request content is not logged, or your phrases already cover the traffic. The run card's breakdown shows where the requests went.
* No Suggestions tab: turn on the phrase-suggestions feature flag, and check the router uses the semantic classifier. To try a change without affecting live traffic, make it on a second router with the same settings that is turned off, wait until a semantic router's status is ready, and then run the misrouted requests through classify.

## Next Steps

> [card] [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md)
>
> CEL variables, scope hierarchy, and the rules that run before routers

> [card] [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md)
>
> Keep a session on one provider and key alongside session-aware tiers

> [card] [Self-Hosted Decision Models](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md)
>
> Run Laya or Nimble as a router's decision model

> [card] [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md)
>
> How routers fit into the full request routing pipeline
