---
title: "Routing: PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-82.md
  - by-subject/bifrost-api/general/bifrost-api-routing-84.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses.

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses

Response 200: Status updated

Content type: application/json. Schema: object
One suggested set of phrases for a cluster of one model router's traffic.

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses (cont. 1)

- id: string
- router_id: string. The model router whose traffic the suggestion came from.
- router_version: string. The router version (its phrase bank) the suggestion was computed against.
- stale: boolean. True when the router now serves a different version than the one the suggestion was computed against.
- status: string. open waits for the user; accepted and dismissed are the user's call and are left alone by later runs; superseded was open when a later run no longer proposed it.. One of: open, accepted, dismissed, superseded
- tier: string. One of: SIMPLE, MEDIUM, COMPLEX
- phrases: array of string
- category: string. Why the cluster needs phrases - no phrase matches it, it matches weakly, it routes confidently to a different tier, its routing is split, or it is one prompt template sent with different fills (its phrases are written from the template's fixed wording).. One of: uncovered, weak, misrouted, mixed, template
- reason: string
- confidence: string
- request_count: integer. Requests in the cluster over the lookback window, sampled ones counted once each.
- coverage: number. Share of the cluster's requests the phrases would take over routing for.
- nearest_phrase: string. The live phrase closest to the cluster's centre.
- nearest_tier: string
- nearest_similarity: number
- example_log_ids: array of string. The requests the suggestion was written from, the most central first.
- current_routing: object, map of string to integer. How the cluster's requests routed, per tier, when the suggestion's last run computed it - a snapshot from that run, not live routing; none counts those no phrase matched. Empty for a suggestion written before it was recorded.
- embedding_signature: string
- run_id: string. The last run that proposed it.
- last_seen_at: string (date-time)
- resolved_at: string (date-time)
- created_at: string (date-time)
- updated_at: string (date-time)

Response 400: Invalid request body, or a status that does not exist. Schema: BifrostError

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: responses (cont. 2)

Response 404: The model router is not saved, or it has no suggestion with this id. Schema: BifrostError

Response 409: The suggestion cannot move to that status from its current one, or it changed since it was read (another decision, or a run superseded it). Schema: BifrostError

Response 500: The suggestion could not be read or updated. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## PUT /api/routing/model-routers/{router_id}/targets

Set a model router's targets

Replaces the model each tier of the router gets, and serves the new targets without restarting the router's classifiers. A tier with no target keeps the request's model; an empty list clears them.

Operation ID: setModelRouterTargets. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/routing/model-routers/{router_id}/targets: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |
