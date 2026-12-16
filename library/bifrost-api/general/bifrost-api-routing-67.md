---
title: "Routing: PUT /api/routing/model-routers/{router_id}/routing: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/routing/model-routers/{router_id}/routing: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-66.md
  - by-subject/bifrost-api/general/bifrost-api-routing-68.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/routing/model-routers/{router_id}/routing: request body.

## PUT /api/routing/model-routers/{router_id}/routing: request body

Required: yes.

Content type: application/json. Schema: object
A change to a model router's routing. Each field sent replaces the stored value; an omitted field keeps it. A non-global scope needs a scope_id, sent or already stored.

- enabled: boolean. Whether the router takes requests.
- scope: string. Scope level. Changing to global drops scope_id.. One of: global, team, customer, virtual_key, user
- scope_id: string or null. ID of the scope's entity. The team, customer or virtual key must exist (400 otherwise); a user scope_id is not checked.
- cel_expression: string. CEL condition over the request as the routing rules left it; empty takes every request in the scope. Cannot use complexity_tier. Sent without query, it clears the stored builder state.
- query: object or null. Visual condition builder state for cel_expression. Not evaluated.
- priority: integer. Order within the scope; lower is tried first. A priority another router in the same scope holds returns 409.

## PUT /api/routing/model-routers/{router_id}/routing: responses

Response 200: Model router routing saved successfully

Content type: application/json. Schema: ModelRouter
A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.

## PUT /api/routing/model-routers/{router_id}/routing: responses (cont. 1)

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
