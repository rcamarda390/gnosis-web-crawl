---
title: "Routing: GET /api/routing/model-routers/{router_id}/suggestions/runs: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}/suggestions/runs: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-77.md
  - by-subject/bifrost-api/general/bifrost-api-routing-79.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}/suggestions/runs: responses (cont. 1).

## GET /api/routing/model-routers/{router_id}/suggestions/runs: responses (cont. 1)

- runs: array of object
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

## GET /api/routing/model-routers/{router_id}/suggestions/runs: responses (cont. 2)

  - error: string. Why the run failed, why a skipped run did not start, or, on a run that succeeded, the clusters it left for the next run.
  - started_at: string (date-time)
  - finished_at: string (date-time)
- next_run_at: string (date-time)

Response 400: Invalid limit. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

Response 500: The runs could not be read. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/suggestions/runs

Start a phrase suggestion run now

Starts a run outside the schedule. It is queued in the background and answers at once with the run's ID; the run appears in the runs listing when it starts. It needs the router's suggestions settings and a suggestion model, not suggestions turned on: with enabled false the run is a one-off, never scheduled, and first embeds the router's logged requests in its window that are not yet captured (the sample_rate share of those whose content was logged, newest first, up to max_clustered_requests). A run started without a suggestion model is accepted and then fails. Refused while the router has no suggestions settings, another run is queued or running, or no phrase bank is serving yet (a previous one still serving while a new one warms is enough).

Operation ID: startComplexitySuggestionRun. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/suggestions/runs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| window | query | no | string | How much of the lookback the run reads, as hours or days (24h, 7d). Omitted reads the whole lookback; shorter than one second or longer than the lookback is 400. |
| router_id | path | yes | string | The model router; an unknown router is 404. |
