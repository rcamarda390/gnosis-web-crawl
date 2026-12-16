---
title: "Routing: POST /api/routing/model-routers/{router_id}/suggestions/impact: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/impact: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-76.md
  - by-subject/bifrost-api/general/bifrost-api-routing-78.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/impact: responses.

## POST /api/routing/model-routers/{router_id}/suggestions/impact: responses

Response 200: Draft replayed

Content type: application/json. Schema: object
What the phrases tried would do to a router's recent captured traffic, added to its saved phrases. Costs are in USD over the window, for the changed requests only. added and skipped say which of the phrases tried were new and which the bank already held.

- added: object, map of string to array of string. The phrases the replay added to the router's saved ones, by tier.
- skipped: array of object. Phrases tried that their tier already holds.
  - tier: string
  - text: string
- window_seconds: integer
- requests: integer. Requests replayed.
- total: integer. Requests captured in the window; more than requests when a sample was replayed.
- tiers: array of object
  - tier: string. One of: SIMPLE, MEDIUM, COMPLEX, none
  - live: integer
  - draft: integer
  - model: object. The model the tier is priced at; absent when the router names none.
    - provider: string
    - model: string
- changed_count: integer
- changed: array of object. The first 25 requests that change tier.
  - log_id: string
  - from: string
  - to: string
  - phrase: string. The draft phrase it now matches; empty when it matches none.
  - similarity: number
  - text: string. The request text, when the caller may read its log.
- attention: array of object. New draft phrases that take requests the live bank placed confidently in another tier.
  - phrase: string
  - tier: string
  - from_tier: string
  - requests: integer
  - log_id: string
  - text: string
- live_cost: number
- draft_cost: number
- savings: number. live_cost minus draft_cost; negative when the draft costs more.
- priced: integer
- unpriced: integer

Response 400: No phrases, an empty or too-long phrase, an unknown tier, a phrase another tier already holds, a bank past its phrase limit, or a window that is not a duration or is longer than the lookback. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/suggestions/impact: responses (cont. 1)

Response 409: The router has no suggestions settings, or the stored router is in a form this version cannot read; save or reset it. Schema: BifrostError

Response 500: The stored router could not be read. Schema: BifrostError

Response 502: The embedding provider failed the draft's new phrases, or the logs could not be read. Schema: BifrostError

Response 503: The router has no warmed phrase bank, phrase suggestions are not available (no log store, or the routing plugin is not loaded), the model router is saved but not loaded, or the config store is not available. Schema: BifrostError

## GET /api/routing/model-routers/{router_id}/suggestions/runs

List phrase suggestion runs

Lists suggestion runs newest first, scheduled and manual, with what each read, created, refreshed and superseded, what its model calls cost, and why it failed if it did. The latest 200 runs are kept.

Operation ID: listComplexitySuggestionRuns. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/{router_id}/suggestions/runs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| limit | query | no | integer | Default: 20 |

## GET /api/routing/model-routers/{router_id}/suggestions/runs: responses

Response 200: Runs retrieved

Content type: application/json. Schema: object
