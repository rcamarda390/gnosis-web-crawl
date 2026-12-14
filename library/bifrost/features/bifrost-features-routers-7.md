---
title: "Routers: Routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Routing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-6.md
  - by-subject/bifrost/features/bifrost-features-routers-8.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Routing.

## Routing

A router's routing decides which requests it takes.

| Field | Description |
| - | - |
| enabled | Whether the router takes requests. A new router starts off |
| scope | global, team, customer, virtual_key, or user. A user scope can be set through the API, or in the Enterprise dashboard; not in config.json |
| scope_id | The team, customer, virtual key, or user ID. Required unless the scope is global. A team, customer, or virtual key must exist |
| cel_expression | Optional CEL condition. Empty takes every request in the scope |
| priority | Order within the scope, lower first. 0 or higher; the dashboard accepts 0 to 1000. Unique among the routers in the same scope, and separate from routing rule priorities |

A router created without routing starts off, global, at the priority after the last global router.

#### Conditions

A condition uses the same CEL variables as [routing rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md): model, provider, request_type, headers, params, virtual_key_id, virtual_key_name, user_id, team_id, team_name, customer_id, customer_name, budget_used, tokens_used, and request. They describe the request as the routing rules left it. A missing header or parameter makes the condition false.

It cannot use complexity_tier: the router decides the tier only after it takes the request. A condition that does not compile, or that uses complexity_tier, is refused when you save it.

```cel theme={null}
headers["x-app"] == "support"                       // One application
request_type == "chat_completion"                   // Chat only, not streaming
team_name == "research" && budget_used < 80         // A team, while it has budget left
```

## Classifier settings reference

These settings are the same for routers and for the deprecated Complexity Router's complexity_analyzer_config.

## Classifier settings reference (cont. 1)

| Field | Type | Default | Description |
| - | - | - | - |
| classifier | string | semantic | Primary classifier: semantic, decision, or llm. A saved block for another classifier is kept but not used |
| decision.provider | string | typesafe | Provider serving the decision model (see Choosing the decision model). Set together with decision.model; omit both for the default |
| decision.model | string | jev-latest | Decision model on that provider, for example gpt-6-luna, @cf/cloudflare/clef-flash, or english (Laya). Set together with decision.provider |
| decision.previous_message_count | integer | 1 | Number of preceding user messages sent with the current request, from 0 to 5; assistant messages are excluded |
| decision.timeout | duration | 1.5s | Maximum wait for one decision-model request. Accepts a duration string or milliseconds as a number |
| decision.min_confidence | number | 0 | Confidence an answer must reach to publish its tier, from 0 to 1. An answer below it publishes no tier. A missing confidence is derived from the tier probabilities; an answer with neither is kept. 0 keeps every answer |
| decision.criteria.<TIER>.definition | string | Shipped definition | Replaces the tier's definition (max 500 characters). <TIER> is SIMPLE, MEDIUM, or COMPLEX |
| decision.criteria.<TIER>.signals | string\[] | Shipped signals | Replaces the tier's whole signal list (max 12 items, 300 characters each) |
| decision.criteria.<TIER>.examples | string\[] | Shipped examples | Replaces the tier's whole example list (max 12 items, 300 characters each) |
| semantic.provider | string | Required | Provider used for embedding calls; must have an enabled key |
| semantic.embedding_model | string | Required | Embedding model (e.g. text-embedding-3-small) |
| semantic.timeout | duration | 1.5s | Ceiling on the inline embedding call; exceeding it leaves the request without a tier |
