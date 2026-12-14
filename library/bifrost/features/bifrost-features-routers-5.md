---
title: "Routers: Configuration (cont. 6)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configuration (cont. 6)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-4.md
  - by-subject/bifrost/features/bifrost-features-routers-6.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configuration (cont. 6).

## Configuration (cont. 6)

> [tab] config.json
>
> Declare routers in the top-level model_routers list. Each entry has an id, a unique name, an optional description, the classifier settings, targets, and routing:
>
> ```json theme={null}
> {
>   "model_routers": [
>     {
>       "id": "support",
>       "name": "Support",
>       "description": "Classifies support traffic",
>       "classifier": "decision",
>       "decision": {
>         "provider": "typesafe",
>         "model": "jev-latest",
>         "previous_message_count": 1,
>         "timeout": "1.5s"
>       },
>       "session": { "enabled": true },
>       "keywords": {
>         "simple_keywords": ["how do I reset my password?"],
>         "medium_keywords": ["why is my invoice higher than last month?"],
>         "complex_keywords": ["plan a zero-downtime migration of our SSO setup."]
>       },
>       "targets": [
>         { "tier": "SIMPLE", "provider": "anthropic", "model": "claude-haiku-5-5", "weight": 1 },
>         { "tier": "MEDIUM", "provider": "anthropic", "model": "claude-sonnet-5-5", "weight": 1 },
>         {
>           "tier": "COMPLEX",
>           "provider": "anthropic",
>           "model": "claude-opus-5-5",
>           "weight": 1,
>           "fallbacks": ["openai/gpt-5"]
>         }
>       ],
>       "routing": {
>         "enabled": true,
>         "scope": "team",
>         "scope_id": "team-support",
>         "cel_expression": "headers[\"x-app\"] == \"support\"",
>         "priority": 0
>       }
>     }
>   ]
> }
> ```
>
> * targets: leave it out to keep the targets set in the dashboard; an empty list clears them. Pin a target's key with key_id. Fallbacks can pin a key by name with provider_key_name, as in routing rules; targets cannot.
> * routing: leave it out to keep the routing set in the dashboard. A new router without it starts off, global, after the other global routers. In config.json, scope is global, team, customer, or virtual_key.

## Configuration (cont. 7)

> * A scope that does not exist yet. A router whose scope_id names no existing team, customer, or virtual key is skipped whole at load with a warning: a stored router keeps its last version, and a new one is not created. It is applied on a later start once the entity exists.
> * Split mode (the default) applies only the parts of a router whose config.json entry changed since the last start, merged into what is stored, so dashboard edits to the rest survive a restart. Phrase lists merge with the stored ones; the decision and semantic blocks are replaced as a whole when they change.
> * "source_of_truth": "config.json" writes each router as the file declares it, and deletes stored routers that a declared model_routers list does not name. In Helm this is bifrost.sourceOfTruth.
> * Each router is applied on its own, so one bad entry is logged and skipped without holding back the others. A gateway without a config store logs a warning and skips model_routers.
