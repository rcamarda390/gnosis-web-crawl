---
title: "Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-75.md
  - by-subject/bifrost-api/general/bifrost-api-routing-77.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 3).

## GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 3)

  - clusters_incoherent: integer. Clusters that were not one kind of request, or got no usable answer.
  - clusters_unreadable: integer. Clusters none of whose example requests could be read back.
  - created: integer
  - refreshed: integer
  - superseded: integer
  - cost: number. Cost of the run's suggestion-model calls, in USD.
  - error: string. Why the run failed, why a skipped run did not start, or, on a run that succeeded, the clusters it left for the next run.
  - started_at: string (date-time)
  - finished_at: string (date-time)
- next_run_at: string (date-time)

Response 400: Unknown status, or a limit or offset out of range. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

Response 500: The suggestions could not be read. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/suggestions/impact

Check what phrases would do to recent traffic

Adds the phrases given, by tier, to the router's saved phrases for this replay only, routes the router's captured requests from the window, by nearest phrase, against the saved bank and against the bank with the phrases added, and reports what would change. Nothing is saved: the phrases are dropped after the replay, and only the add phrases endpoint saves phrases. A phrase its tier already holds is skipped and reported; one another tier holds is refused. A window that reaches back before the router captured requests is first filled from its logs. Reported: each tier's request counts under both, the requests that change tier (the first 25 listed with their text when the caller may read their logs), and new phrases that take requests the live bank placed confidently in another tier. Past 10,000 requests a uniform sample of the window is replayed.

Only requests that change tier are priced, both sides at the router's current models: their logged tokens at the highest-weighted target model of their live tier (or, when the live tier has no target, the model that served them), and at the router's highest-weighted target model for their new tier, at list price before caching. A change into no match, to a tier without a target model or known price, or of a log that is gone is counted as unpriced. A sampled replay's costs are scaled up to the whole window. Draft phrases the live bank lacks are embedded with the router's embedding model.

Operation ID: replayComplexitySuggestionImpact. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/suggestions/impact: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| window | query | no | string | Hours or days (24h, 7d); omitted is the whole lookback. |

## POST /api/routing/model-routers/{router_id}/suggestions/impact: request body

Required: yes.

Content type: application/json. Schema: object

- phrases: object, required. Phrases by tier, keyed SIMPLE, MEDIUM or COMPLEX; the gateway also accepts these keys in any case. A phrase is compared as the bank compares phrases, ignoring case and runs of whitespace.
  - SIMPLE: array of string
  - MEDIUM: array of string
  - COMPLEX: array of string
- min_similarity: number. The similarity floor the draft would save, when the draft changes it; the draft side is replayed at it and the live side at the serving floor. Omitted replays the draft at the serving floor. At least 0 and less than 1.
