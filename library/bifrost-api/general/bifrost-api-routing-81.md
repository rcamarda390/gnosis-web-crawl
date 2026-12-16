---
title: "Routing: POST /api/routing/model-routers/{router_id}/suggestions/test: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/test: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-80.md
  - by-subject/bifrost-api/general/bifrost-api-routing-82.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/test: request body.

## POST /api/routing/model-routers/{router_id}/suggestions/test: request body

Required: yes.

Content type: application/json. Schema: object

- phrases: array of object, required
  - tier: string, required. One of: SIMPLE, MEDIUM, COMPLEX
  - text: string, required. At most 2,000 characters once trimmed, the phrase bank's own limit.
- suggestion_id: string. Route this suggestion's examples.
- log_ids: array of string. Route these logs, instead of or as well as a suggestion's examples. They are routed first; a log that is gone or cannot be read is skipped, and at most 32 readable examples are routed. More than 256 is 400.

## POST /api/routing/model-routers/{router_id}/suggestions/test: responses

Response 200: Phrases tested

Content type: application/json. Schema: object

- phrases: array of object
  - tier: string
  - text: string
  - nearest_existing: object
    - tier: string
    - phrase: string
    - similarity: number
    - accepted: boolean. Whether the similarity clears semantic.min_similarity.
    - candidate: boolean. Whether the phrase is one being tested.
- examples: array of object
  - log_id: string
  - text: string
  - current: object
    - tier: string
    - phrase: string
    - similarity: number
    - accepted: boolean. Whether the similarity clears semantic.min_similarity.
    - candidate: boolean. Whether the phrase is one being tested.
  - with_phrases: object
    - tier: string
    - phrase: string
    - similarity: number
    - accepted: boolean. Whether the similarity clears semantic.min_similarity.
    - candidate: boolean. Whether the phrase is one being tested.
  - changed: boolean
- taken_over: number. Share of the examples whose nearest phrase is one of the tested phrases. It counts the nearest phrase whether or not its similarity clears min_similarity, so it is not the share the router would route by the tested phrases; each example's with_phrases.accepted says that.

Response 400: No phrases, too many, a phrase without text or a valid tier, or a phrase over 2,000 characters. Schema: BifrostError

Response 404: The model router is not saved, or the suggestion_id sent is not one of its suggestions. Schema: BifrostError

Response 500: The suggestion or the example logs could not be read. Schema: BifrostError

Response 502: The embedding provider failed. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}

Get a phrase suggestion with its examples

Returns one suggestion and the text of the requests it was written from, read from their logs within the caller's access scope. An example whose log was deleted, hides its content, or is outside the caller's access is listed without text.

Operation ID: getComplexitySuggestion. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| suggestion_id | path | yes | string |  |

## GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses

Response 200: Suggestion retrieved

Content type: application/json. Schema: object
