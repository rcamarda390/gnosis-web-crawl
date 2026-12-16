---
title: "Routing: GET /api/routing/model-routers/defaults: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/defaults: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-40.md
  - by-subject/bifrost-api/general/bifrost-api-routing-42.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/defaults: responses (cont. 4).

## GET /api/routing/model-routers/defaults: responses (cont. 4)

    - prompt: string. Replaces the shipped classification guidance (max 4000 characters); empty means the shipped guidance is used. The tier-name and response-format reinforcement is appended by the gateway either way and cannot be edited.
    - message_history_count: integer. How many of the most recent user messages are given to the classifier, oldest first (default 1, the latest message only). Only user turns count; system prompts and assistant replies are never sent.
    - count_toward_budgets: boolean. Whether classification completion cost counts toward virtual-key budgets (record-only, never enforced; default false)
  - session: object. Session-aware complexity routing. When enabled and a supported session identity is present, Bifrost retains the highest tier observed across normally sequential turns for 24 hours of inactivity. It uses the configured primary classifier and is independent of provider session stickiness.
    - enabled: boolean, required. Enable monotonic session tier retention; default is false.
- decision_defaults: object. The decision model's shipped per-tier guidance, as the router status endpoint serves it.
  - criteria: object, map of string to object. Each tier's shipped definition, signals and examples, keyed by tier (SIMPLE, MEDIUM, COMPLEX).
    - definition: string
    - signals: array of string
    - examples: array of string
- llm_default_prompt: string. The llm classifier's shipped classification prompt.

## GET /api/routing/model-routers/{router_id}

Get a model router

Returns one model router.

Operation ID: getModelRouter. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/{router_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |

## GET /api/routing/model-routers/{router_id}: responses

Response 200: Model router retrieved successfully

Content type: application/json. Schema: ModelRouter
A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.
