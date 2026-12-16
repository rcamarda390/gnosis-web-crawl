---
title: "Routing: POST /api/routing/model-routers: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-38.md
  - by-subject/bifrost-api/general/bifrost-api-routing-40.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers: responses.

## POST /api/routing/model-routers: responses

Response 200: Model router created successfully

Content type: application/json. Schema: ModelRouter
A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.

- (fields of ModelRouter listed above)

Response 400: Bad request. Schema: BifrostError

Response 409: Conflict with the current state of the resource. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/routing/model-routers/defaults

Get model router defaults

Returns what a new model router starts from, so a client can show it before saving anything - the built-in config with its reference phrases, the decision model's per-tier guidance, and the llm classifier's default prompt.

Operation ID: getModelRouterDefaults. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/defaults: responses

Response 200: Model router defaults retrieved successfully

Content type: application/json. Schema: ModelRouterDefaults
What a new model router starts from.

## GET /api/routing/model-routers/defaults: responses (cont. 1)

- config: any and any and any. Full runtime configuration for complexity routing analysis.
  - tier_boundaries: object. Deprecated score thresholds for the retired lexical complexity classifier. This block is optional and ignored by semantic classification, but remains accepted for backward compatibility. When supplied, values must satisfy 0 < simple_medium < medium_complex < 1.. Deprecated
    - simple_medium: number, required. Deprecated score boundary between SIMPLE and MEDIUM tiers (ignored by semantic classification). Deprecated
    - medium_complex: number, required. Deprecated score boundary between MEDIUM and COMPLEX tiers (ignored by semantic classification). Deprecated
  - keywords: object, required. Reference phrases for semantic complexity classification, one list per tier. Each request is embedded and takes the tier of its nearest phrase. Entries should be whole example prompts rather than individual keywords. Each phrase is limited to 2000 characters, the normalized lists may contain at most 750 phrases combined, and the same phrase cannot appear in two tiers. The field names predate semantic classification and are kept for backward compatibility.
    - simple_keywords: array of string, required. Reference phrases for the SIMPLE tier (50 built-in defaults)
    - medium_keywords: array of string, required. Reference phrases for the MEDIUM tier (50 built-in defaults)
    - complex_keywords: array of string, required. Reference phrases for the COMPLEX tier (50 built-in defaults)
  - classifier: string. Primary complexity classifier; omitted configuration keeps the semantic default. llm classifies with the model in the llm block.. One of: semantic, decision, llm. Default: "semantic"
  - semantic: object. Embedding configuration for semantic complexity classification. When absent, no complexity tier is published and rules referencing complexity_tier fall through. The provider must have an enabled key.
