---
title: "Routers: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-2.md
  - by-subject/bifrost/features/bifrost-features-routers-4.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configuration (cont. 2).

## Configuration (cont. 2)

> * Weight. When a tier has several targets, requests are split by weight. The weights in a tier must add up to 1.
> * Add Fallback: a fallback chain used when this target is chosen.
>
> Add model adds another target to a tier. A tier with no model keeps the model the request asked for.
>
> Routing tab
>
> Router Routing tab showing a global scope, priority 10, the expression provider == anthropic, and the Active switch, below a note that routing rules run first
>
> Choose which requests the router takes. The row shows the scope, priority, condition, and an Active switch. Select the pencil to open Edit router, which holds:
>
> * Name and Description.
> * Turn on the router. While it is off, the router takes no requests.
> * Scope: global, or a team, customer, or virtual key (and a user, on Enterprise).
> * Priority: lower is tried first within a scope. Routers have their own priorities, separate from routing rules.
> * Condition: built with the condition builder or written in CEL. Leave it empty to take every request in the scope.
>
> Save sends only what changed. The Active switch sends only the on/off state, so it never writes back a scope or priority someone else changed.
>
> When enabled routing rules use complexity_tier, this tab warns that the same request is classified twice, once by the deprecated Complexity Router and once by this router, and links to the rules. See Moving from the Complexity Router.

## Configuration (cont. 3)

> [tab] API
>
> > [!NOTE]
> >
> > Every endpoint is under /api/routing/model-routers. Request bodies are decoded strictly: an unknown or misspelled field is a 400, not ignored.
>
> | Method and path | What it does |
> | - | - |
> | GET /api/routing/model-routers | List routers |
> | POST /api/routing/model-routers | Create a router (classifier settings, and optionally its routing) |
> | GET /api/routing/model-routers/defaults | The built-in configuration, decision guidance, and LLM prompt a new router starts from |
> | GET /api/routing/model-routers/{router_id} | Get one router, with its targets and routing |
> | PUT /api/routing/model-routers/{router_id} | Rename it, change its description, or replace its classifier settings |
> | DELETE /api/routing/model-routers/{router_id} | Delete it with its targets and routing |
> | POST /api/routing/model-routers/{router_id}/reset | Restore the built-in reference phrases, keeping everything else |
> | PUT /api/routing/model-routers/{router_id}/targets | Replace its targets |
> | PUT /api/routing/model-routers/{router_id}/routing | Change its routing |
> | GET /api/routing/model-routers/{router_id}/status | Classifier readiness and semantic warmup |
> | POST /api/routing/model-routers/{router_id}/status/retry | Restart a failed semantic warmup |
> | POST /api/routing/model-routers/{router_id}/classify | Test the router on statements you supply |
> | POST /api/routing/model-routers/{router_id}/phrases | Add reference phrases and serve them. See Phrase suggestions for this and the /suggestions endpoints |
>
> ```bash theme={null}
> # 1. Create a router with the decision model. It starts off.
> curl -X POST http://localhost:8080/api/routing/model-routers \
>   -H "Content-Type: application/json" \
>   -d '{
>     "id": "support",
>     "name": "Support",
>     "description": "Classifies support traffic",
>     "classifier": "decision",
