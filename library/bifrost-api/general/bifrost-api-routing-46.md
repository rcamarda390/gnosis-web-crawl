---
title: "Routing: GET /api/routing/model-routers/{router_id}: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-45.md
  - by-subject/bifrost-api/general/bifrost-api-routing-47.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}: responses (cont. 9).

## GET /api/routing/model-routers/{router_id}: responses (cont. 9)

  - priority: integer. Order within the scope; lower is tried first. Unique within the same scope and scope_id among model routers, separate from routing rule priorities; a duplicate returns 409.. Default: 0

Response 404: Resource not found. Schema: BifrostError

Response 409: The router is stored in a form this version cannot read; save or reset it. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/routing/model-routers/{router_id}

Update a model router

Changes a router's name, description and classifier config, and hot-reloads it. The id in the path names the router. Only what the body sends changes - an omitted name or description keeps the stored one, and a body without any classifier setting keeps the stored config; a body with classifier settings replaces the whole config. Targets and routing in the body are ignored and stay as stored; each is set on its own endpoint.

Operation ID: updateModelRouter. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/routing/model-routers/{router_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |

## PUT /api/routing/model-routers/{router_id}: request body

Required: yes.

Content type: application/json. Schema: ModelRouterUpdate
A change to a model router. Only what the body sends changes - an omitted name or description keeps the stored one, and a body without any classifier setting keeps the stored config; a body with classifier settings replaces the whole config, under the same cross-field rules as ModelRouter. Targets and routing are ignored; each is set on its own endpoint.

## PUT /api/routing/model-routers/{router_id}: request body (cont. 1)

- id: string. Ignored; the id in the path names the router.
- name: string. Display name, unique across routers.
- description: string
- tier_boundaries: object. Deprecated score thresholds for the retired lexical complexity classifier. This block is optional and ignored by semantic classification, but remains accepted for backward compatibility. When supplied, values must satisfy 0 < simple_medium < medium_complex < 1.. Deprecated
  - simple_medium: number, required. Deprecated score boundary between SIMPLE and MEDIUM tiers (ignored by semantic classification). Deprecated
  - medium_complex: number, required. Deprecated score boundary between MEDIUM and COMPLEX tiers (ignored by semantic classification). Deprecated
- keywords: object. Reference phrases for semantic complexity classification, one list per tier. Each request is embedded and takes the tier of its nearest phrase. Entries should be whole example prompts rather than individual keywords. Each phrase is limited to 2000 characters, the normalized lists may contain at most 750 phrases combined, and the same phrase cannot appear in two tiers. The field names predate semantic classification and are kept for backward compatibility.
  - simple_keywords: array of string, required. Reference phrases for the SIMPLE tier (50 built-in defaults)
  - medium_keywords: array of string, required. Reference phrases for the MEDIUM tier (50 built-in defaults)
  - complex_keywords: array of string, required. Reference phrases for the COMPLEX tier (50 built-in defaults)
- classifier: string. Primary complexity classifier. llm classifies with the model in the llm block.. One of: semantic, decision, llm. Default: "semantic"
- semantic: object. Embedding configuration for semantic complexity classification. When absent, no complexity tier is published and rules referencing complexity_tier fall through. The provider must have an enabled key.
