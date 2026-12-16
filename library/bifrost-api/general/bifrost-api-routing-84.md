---
title: "Routing: PUT /api/routing/model-routers/{router_id}/targets: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/routing/model-routers/{router_id}/targets: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-83.md
  - by-subject/bifrost-api/general/bifrost-api-routing-85.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/routing/model-routers/{router_id}/targets: request body.

## PUT /api/routing/model-routers/{router_id}/targets: request body

Required: yes.

Content type: application/json. Schema: ModelRouterTargetsRequest
The targets that replace a model router's. Weights within a tier sum to 1; an empty list clears them.

- targets: array of ModelRouterTarget, required
  - tier: string, required. One of: SIMPLE, MEDIUM, COMPLEX
  - provider: string or null. Target provider (omit to keep the request's provider). Moving to another provider clears a key the routing rules pinned.
  - model: string or null. Target model (omit to keep the request's model)
  - key_id: string or null. UUID of the API key to pin for this target
  - weight: number (double), required. Probability weight within the tier; the weights of a tier sum to 1.
  - fallbacks: array of one of: string, object. Fallback chain used when this target is chosen. A non-empty list replaces the request's chain; omit it or send [] to keep the chain the routing rules set.
    - variant 2: object
      - provider: string, required. Fallback provider
      - model: string or null. Fallback model (omit or empty to use the incoming request model)
      - key_id: string or null. UUID of the API key to pin for this fallback (omit for load-balanced key selection). A fallback whose pinned key is missing from the provider's pool is skipped.
  - variant 1: object
    - provider: string, required
  - variant 2: object
    - model: string, required

## PUT /api/routing/model-routers/{router_id}/targets: responses

Response 200: Model router targets saved successfully

Content type: application/json. Schema: ModelRouter
A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.

## PUT /api/routing/model-routers/{router_id}/targets: responses (cont. 1)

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
