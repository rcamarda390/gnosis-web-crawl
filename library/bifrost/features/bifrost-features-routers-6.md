---
title: "Routers: Configuration (cont. 8)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configuration (cont. 8)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-5.md
  - by-subject/bifrost/features/bifrost-features-routers-7.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configuration (cont. 8).

## Configuration (cont. 8)

> [tab] Helm
>
> The chart renders bifrost.modelRouters as the top-level model_routers list in config.json, passing every field through as written, so routers take the same fields as in config.json. Omit the key (the default) to render nothing and keep the routers that are stored. Any declared list is rendered, [] included: with config.json as the source of truth, routers the list does not name are removed, so modelRouters: [] deletes every stored router.
>
> ```yaml theme={null}
> bifrost:
>   modelRouters:
>     - id: "support"
>       name: "Support"
>       description: "Classifies support traffic"
>       classifier: decision
>       decision:
>         provider: typesafe
>         model: jev-latest
>       keywords:
>         simple_keywords: ["how do I reset my password?"]
>         medium_keywords: ["why is my invoice higher than last month?"]
>         complex_keywords: ["plan a zero-downtime migration of our SSO setup."]
>       targets:                                   # weights within a tier sum to 1
>         - tier: SIMPLE
>           provider: "anthropic"
>           model: "claude-haiku-5-5"
>           weight: 1
>         - tier: MEDIUM
>           provider: "anthropic"
>           model: "claude-sonnet-5-5"
>           weight: 1
>         - tier: COMPLEX
>           provider: "anthropic"
>           model: "claude-opus-5-5"
>           weight: 1
>           fallbacks: ["openai/gpt-5"]
>       routing:
>         enabled: true
>         scope: "team"
>         scope_id: "team-support"                 # the team's ID, not its name
>         cel_expression: "headers[\"x-app\"] == \"support\""
>         priority: 0
> ```
>
> See [Model Routers in the Helm guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md) for the full field list.

## Models (targets)

A router's targets set the model each tier gets. Each target has:

| Field | Description |
| - | - |
| tier | SIMPLE, MEDIUM, or COMPLEX |
| provider | Provider to send the request to. Omit to keep the request's provider |
| model | Model to send the request to. Omit to keep the request's model |
| key_id | Optional ID of a provider key to pin. Requires provider |
| weight | Share of the tier's requests, greater than 0. The weights in a tier must add up to 1 |
| fallbacks | Optional fallback chain used when this target is chosen, as strings ("openai/gpt-4o", or "openai/" for the model the router received) or objects that can pin a key |

A target must set a provider, a model, or both, and a tier cannot list the same provider, model, and key twice. A tier with no targets keeps the request's model.
