---
title: "Routers: Configuration (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configuration (cont. 4)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-3.md
  - by-subject/bifrost/features/bifrost-features-routers-5.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configuration (cont. 4).

## Configuration (cont. 4)

>     "decision": { "provider": "typesafe", "model": "jev-latest", "timeout": "1.5s" },
>     "keywords": {
>       "simple_keywords": ["how do I reset my password?"],
>       "medium_keywords": ["why is my invoice higher than last month?"],
>       "complex_keywords": ["plan a zero-downtime migration of our SSO setup."]
>     }
>   }'
>
> # 2. Pick each tier's model
> curl -X PUT http://localhost:8080/api/routing/model-routers/support/targets \
>   -H "Content-Type: application/json" \
>   -d '{
>     "targets": [
>       { "tier": "SIMPLE",  "provider": "anthropic", "model": "claude-haiku-5-5",  "weight": 1 },
>       { "tier": "MEDIUM",  "provider": "anthropic", "model": "claude-sonnet-5-5", "weight": 1 },
>       { "tier": "COMPLEX", "provider": "anthropic", "model": "claude-opus-5-5",   "weight": 1,
>         "fallbacks": ["openai/gpt-5"] }
>     ]
>   }'
>
> # 3. Set its routing and turn it on
> curl -X PUT http://localhost:8080/api/routing/model-routers/support/routing \
>   -H "Content-Type: application/json" \
>   -d '{
>     "enabled": true,
>     "scope": "team",
>     "scope_id": "team-support",
>     "cel_expression": "headers[\"x-app\"] == \"support\"",
>     "priority": 0
>   }'
>
> # Turn it off later; scope, condition, and priority are kept
> curl -X PUT http://localhost:8080/api/routing/model-routers/support/routing \
>   -H "Content-Type: application/json" \
>   -d '{ "enabled": false }'
> ```
>
> * Create. An omitted id is generated. IDs use letters, digits, -, and _, up to 64 characters, and defaults is reserved. Names are unique, up to 255 characters. All three keywords lists are required, even for a decision-model or LLM router; start from the ones GET .../defaults returns. Targets are ignored on create: set them with PUT .../targets.

## Configuration (cont. 5)

> * Update. A body without classifier settings changes only the name and description. A body with any classifier setting replaces the whole configuration, as the Complexity Router's update did. Targets and routing are never changed by this endpoint.
> * Targets. targets is required. Send [] to clear them.
> * Routing. Only the fields you send change, so turning a router on or off keeps its scope, condition, and priority. A priority already taken in the scope returns 409; a scope entity that does not exist returns 400.
> * Classifier settings are the same as the Complexity Router's; see the settings reference.
