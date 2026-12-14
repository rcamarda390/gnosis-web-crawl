---
title: "Routers: What happens until then"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: What happens until then."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-22.md
  - by-subject/bifrost/features/bifrost-features-routers-24.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: What happens until then.

## What happens until then

* Nothing breaks. The Complexity Router and your complexity_tier rules keep working as they do today.
* Routers start empty. A new router starts from the built-in defaults, not from your Complexity Router settings.
* Routers do not feed complexity_tier. Your rules keep reading it from the Complexity Router.
* Running both classifies twice. A request that matches a complexity_tier rule is classified by the Complexity Router while the rules run, and again by the router that then takes it. That adds latency and, for a decision model, a second billed call. The router's Routing tab warns about these rules.

## What maps to what

| Complexity Router | Router |
| - | - |
| Models > Complexity Router settings: classifier, tier guidance, phrases, embedding, fallback, LLM prompt, session-aware routing | A router's Configuration tab (same settings) |
| governance.complexity_analyzer_config in config.json | An entry in the top-level model_routers list, plus id and name |
| Helm bifrost.governance.complexityAnalyzerConfig | Helm bifrost.modelRouters |
| /api/routing/complexity-analyzer-config and -status | /api/routing/model-routers/{router_id} and .../status |
| A rule's complexity_tier == "X" and its targets | The router's model for tier X (Models tab or targets) |
| complexity_tier in ["MEDIUM", "COMPLEX"] | The same model on both tiers |
| A rule's other conditions (headers, team, request type) | The router's condition, without complexity_tier |
| A rule's scope and scope ID | The router's scope and scope ID |
| A rule's fallbacks | The fallbacks on each tier's target |
| A rule's priority | The router's priority, in the routers' own priority space |
| Governance permission (Enterprise) | Routers permission |

## Steps

1. Find the rules to move

In Models > Routing Rules, search for complexity_tier. Note each rule's tier, scope, other conditions, targets, and fallbacks. Rules with the same scope and conditions that differ only by tier become one router.

2. Note your Complexity Router settings

Open Models > Complexity Router, or GET /api/routing/complexity-analyzer-config. Note anything you changed from the defaults: the classifier, tier guidance, reference phrases, embedding settings, fallback, LLM prompt, and session-aware routing.

3. Create a router

In Models > Routers, select New router, choose the same classifier, and re-enter your changes on Configuration. To copy every setting at once, post the Complexity Router's configuration as a new router:

```bash theme={null}
curl -s http://localhost:8080/api/routing/complexity-analyzer-config \
  | jq '. + {id: "general", name: "General"}' \
  | curl -X POST http://localhost:8080/api/routing/model-routers \
      -H "Content-Type: application/json" -d @-
```

4. Pick each tier's model

On Models, give each tier the target its rule had, with the same key and fallbacks. A rule that matched several tiers becomes the same target on each of them.

5. Set the routing

On Routing, set the rule's scope, and its condition without the complexity_tier part. A global rule with no other condition becomes a global router with an empty condition.

6. Test it

Run a labelled sample through classify and compare the tiers with what your rules produced. The router is still off, so live traffic is unaffected.

7. Switch over

Turn the router on and turn off its complexity_tier rules in the same change window. While both are on, the rule changes the model first and the router then classifies the request again and replaces it.

8. Watch the router's traffic

## Steps (cont. 1)

On the router's Overview, check the requests per tier, then View requests to read individual decisions. Once no enabled rule uses complexity_tier, the Complexity Router no longer classifies anything, and you can leave its settings as they are.
