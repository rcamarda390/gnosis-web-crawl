---
title: "Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-79.md
  - by-subject/bifrost-api/general/bifrost-api-routing-81.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: parameters.

## POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| run_id | path | yes | string |  |
| router_id | path | yes | string | The model router; an unknown router is 404. |

## POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: responses

Response 200: Run cancelled, or asked to stop

Content type: application/json. Schema: object

- id: string
- router_id: string
- router_version: string
- window_start: string (date-time). Start of the window the run read; it ends at started_at.
- triggered_by: string. One of: schedule, manual
- status: string. cancelled runs were stopped by a user; what they had written is kept.. One of: queued, skipped, running, succeeded, failed, cancelled
- stage: string. How far a running run got; absent once it ends.. One of: backfilling, reading, clustering, suggesting, saving
- embedding_signature: string
- model: string. provider/model the suggestions were written with.
- prompt_hash: string. SHA-256 of the instructions and tier guidance in force.
- requests_read: integer. Captured requests in the window.
- requests_clustered: integer. The sample the clusters were formed from.
- requests_assigned: integer. Requests counted into the clusters after the sample.
- requests_skipped: integer. Requests past the counting bound, read into no cluster.
- requests_grouped: integer. Requests in clusters big enough to keep.
- clusters: integer
- clusters_decided: integer. Clusters matching an accepted or dismissed suggestion, not asked about again.
- clusters_over_limit: integer. Clusters not suggested because of this run's limits: past the bound on clusters asked per run, or after the phrases already written filled the room left in the phrase bank.
- clusters_asked: integer
- clusters_done: integer. Clusters asked about so far; equals clusters_asked once the run ends.
- clusters_failed: integer
- clusters_covered: integer. Clusters the phrase bank already routes well.
- clusters_incoherent: integer. Clusters that were not one kind of request, or got no usable answer.
- clusters_unreadable: integer. Clusters none of whose example requests could be read back.
- created: integer
- refreshed: integer
- superseded: integer
- cost: number. Cost of the run's suggestion-model calls, in USD.

## POST /api/routing/model-routers/{router_id}/suggestions/runs/{run_id}/cancel: responses (cont. 1)

- error: string. Why the run failed, why a skipped run did not start, or, on a run that succeeded, the clusters it left for the next run.
- started_at: string (date-time)
- finished_at: string (date-time)

Response 404: The model router is not saved, or it has no run with this id. Schema: BifrostError

Response 409: The run has already ended, or suggestions have nowhere to be kept. Schema: BifrostError

Response 500: The run could not be cancelled. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/suggestions/test

Test phrases against routed requests

Routes example requests the way the semantic router does, by nearest phrase, against the serving phrase bank and against the bank with the given phrases added, without saving anything. Use it to try an edited phrase before staging it. Each tested phrase also reports its nearest existing phrase, which shows a near-duplicate. The phrases and examples are embedded with the router's embedding model.

Operation ID: testComplexitySuggestionPhrases. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/suggestions/test: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
