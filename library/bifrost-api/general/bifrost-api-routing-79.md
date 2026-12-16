---
title: "Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-78.md
  - by-subject/bifrost-api/general/bifrost-api-routing-80.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs: responses.

## POST /api/routing/model-routers/{router_id}/suggestions/runs: responses

Response 202: Run started

Content type: application/json. Schema: object

- run_id: string

Response 400: The window is not a duration, is shorter than one second, or is longer than the lookback. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

Response 409: The router has no suggestions settings, or a run is already queued or running. Schema: BifrostError

Response 500: The run could not be started. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), the model router is saved but not loaded, or it has no warmed phrase bank to suggest against yet. Schema: BifrostError

## GET /api/routing/model-routers/{router_id}/suggestions/runs/estimate

Estimate a phrase suggestion run

Sizes a run of the router's current settings over a window without starting it: how many captured requests the window holds, the size of the sample the run would cluster, how many more requests it would try to assign to the clusters it finds, how many fall past its assignment bound, and at most how many suggestion-model calls it would make. These describe the work planned, not its outcome. The count reads only captured timestamps where the vector store can page that read; on one that cannot (Pinecone), the window is counted again through the vector read, a page at a time, so the estimate reads vectors there.

Operation ID: estimateComplexitySuggestionRun. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/model-routers/{router_id}/suggestions/runs/estimate: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| window | query | no | string | Hours or days (24h, 7d); omitted is the whole lookback. Shorter than one second or longer than the lookback is 400. |

## GET /api/routing/model-routers/{router_id}/suggestions/runs/estimate: responses

Response 200: Run estimated

Content type: application/json. Schema: object

- requests: integer. Requests in the window, captured and to be backfilled.
- clustered: integer. Size of the sample of the window the run would cluster, up to its clustering budget.
- assigned: integer. Requests outside the sample the run would try to assign to the clusters it finds. A request joins a cluster only if it is close enough to one, so fewer may end up counted.
- skipped: integer. Requests past the run's assignment bound, not counted.
- max_model_calls: integer. The most suggestion-model calls the run could make.
- backfill: integer. Requests in the window from before the router captured them, which the run embeds from their logs first (up to the run's clustering budget); counted in requests. Omitted when none.
- backfill_unknown: boolean. True when what a run would embed from logs could not be planned; requests then counts only what is captured. Omitted when false.

Response 400: The window is not a duration, is shorter than one second, or is longer than the lookback. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

Response 409: The router has no suggestions settings. Schema: BifrostError

Response 500: The run could not be estimated. Schema: BifrostError

Response 503: The router has no warmed phrase bank, phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel

Cancel a phrase suggestion run

Stops a queued or running run, on whichever gateway node runs it. A queued run is recorded as cancelled at once. A running run stops at its next check and records itself as cancelled, keeping what it had written; the call waits a few seconds for that and returns the run as it ended, or, if it has not stopped by then, as it stands, still running.

Operation ID: cancelComplexitySuggestionRun. Auth: ManagementBearerAuth or BasicAuth.
