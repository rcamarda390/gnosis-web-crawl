---
title: "Routing: POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-73.md
  - by-subject/bifrost-api/general/bifrost-api-routing-75.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 2).

## POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 2)

- capture_available: boolean. Whether there is a vector store to keep captured request vectors in, for phrase suggestions. When false, capture_unavailable_reason says why.
- capture_unavailable_reason: string. Why requests are not captured: no_vector_store = no top-level vector store is configured; embedded_vector_store = the configured store is the embedded one (Chromem), which capture does not use. Absent when capture_available is true.. One of: no_vector_store, embedded_vector_store
- llm: object. Present on status reads, where state is disabled when no llm block is configured; left out when the llm status could not be read, and in the warmup retry response.
  - state: string. disabled = no llm configuration; ready = the llm block is configured. The classifier has no warmup, so it is ready as soon as it is saved.. One of: disabled, ready
- suggestion_default_instructions: string. The shipped phrase-suggestion instructions, served so a configuration client can seed its editor and offer a reset. The tier definitions and fixed output and safety rules are not exposed.
- suggestion_default_tier_instructions: string. The shipped tier-step instructions for suggestions, served so a configuration client can seed its editor and offer a reset. The tier definitions, examples and fixed output and safety rules are not exposed.
- suggestion_default_tier_prompt: string. Model router status only: the llm tier prompt this router's suggestion runs send while it is not edited, rendered from the router (its tier definitions and its own phrases as examples).
- suggestion_default_tier_criteria: object, map of string to object. Model router status only: the per-tier criteria a decision tier step sends while they are not edited, rendered from the router.
  - definition: string
  - signals: array of string
  - examples: array of string

## POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 3)

- llm_default_prompt: string. The shipped classification guidance, served so a configuration client can seed its prompt editor and offer a reset without holding a copy that drifts from the gateway's. Present on status reads whether or not an llm block is configured; left out with llm, and in the warmup retry response.
- decision_defaults: object. The shipped decision-model per-tier criteria, served so a configuration client can seed its editors and offer resets. Filled on status reads; in the warmup retry response criteria is null. The fixed question, decision rule, and context rule are not exposed.
  - criteria: object or null, map of string to object
    - definition: string
    - signals: array of string
    - examples: array of string

Response 404: The model router is not saved. Schema: BifrostError

Response 409: The router's semantic classifier warmup is not currently failed. Schema: BifrostError

Response 503: The model router is saved but not loaded (the message says why), or the routing plugin could not retry its warmup. Schema: BifrostError

## GET /api/routing/model-routers/{router_id}/suggestions

List phrase suggestions

Lists stored phrase suggestions for the semantic complexity router, largest cluster first, with how many there are per status, the last run, and when the next scheduled run is. Suggestions are written by runs over a sample of routed traffic; see the suggestions block of the model router config.

Operation ID: listComplexitySuggestions. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/{router_id}/suggestions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| status | query | no | string | Comma-separated statuses to list (open, accepted, dismissed, superseded); default open. |
| limit | query | no | integer | Page size; default 100, at most 500. |
| offset | query | no | integer | Suggestions to skip, in list order; default 0. |

## GET /api/routing/model-routers/{router_id}/suggestions: responses

Response 200: Suggestions retrieved

Content type: application/json. Schema: object
