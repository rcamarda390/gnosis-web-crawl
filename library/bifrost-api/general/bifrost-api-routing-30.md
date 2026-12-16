---
title: "Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-29.md
  - by-subject/bifrost-api/general/bifrost-api-routing-31.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 3).

## POST /api/routing/complexity-analyzer-status/retry: responses (cont. 3)

- llm_default_prompt: string. The shipped classification guidance, served so a configuration client can seed its prompt editor and offer a reset without holding a copy that drifts from the gateway's. Present on status reads whether or not an llm block is configured; left out with llm, and in the warmup retry response.
- decision_defaults: object. The shipped decision-model per-tier criteria, served so a configuration client can seed its editors and offer resets. Filled on status reads; in the warmup retry response criteria is null. The fixed question, decision rule, and context rule are not exposed.
  - criteria: object or null, map of string to object
    - definition: string
    - signals: array of string
    - examples: array of string

Response 409: The semantic classifier is not currently failed. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/routing/model-routers

List model routers

Returns every model router, oldest first. The list is empty until a router is created. A router stored in a form this version cannot read is left out of the list.

Operation ID: listModelRouters. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers: responses

Response 200: Model routers retrieved successfully

Content type: application/json. Schema: ModelRouterList

- routers: array of ModelRouter
  - id: string. Stable router id; generated when omitted on create. defaults is reserved, since it names the endpoint that serves a new router's defaults.
  - name: string, required. Display name, unique across routers.
  - description: string
  - tier_boundaries: object. Deprecated score thresholds for the retired lexical complexity classifier. This block is optional and ignored by semantic classification, but remains accepted for backward compatibility. When supplied, values must satisfy 0 < simple_medium < medium_complex < 1.. Deprecated
    - simple_medium: number, required. Deprecated score boundary between SIMPLE and MEDIUM tiers (ignored by semantic classification). Deprecated
    - medium_complex: number, required. Deprecated score boundary between MEDIUM and COMPLEX tiers (ignored by semantic classification). Deprecated
  - keywords: object, required. Reference phrases for semantic complexity classification, one list per tier. Each request is embedded and takes the tier of its nearest phrase. Entries should be whole example prompts rather than individual keywords. Each phrase is limited to 2000 characters, the normalized lists may contain at most 750 phrases combined, and the same phrase cannot appear in two tiers. The field names predate semantic classification and are kept for backward compatibility.
    - simple_keywords: array of string, required. Reference phrases for the SIMPLE tier (50 built-in defaults)
    - medium_keywords: array of string, required. Reference phrases for the MEDIUM tier (50 built-in defaults)
    - complex_keywords: array of string, required. Reference phrases for the COMPLEX tier (50 built-in defaults)
  - classifier: string. Primary complexity classifier. llm classifies with the model in the llm block.. One of: semantic, decision, llm. Default: "semantic"
