---
title: "Routing: GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-81.md
  - by-subject/bifrost-api/general/bifrost-api-routing-83.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses (cont. 1).

## GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses (cont. 1)

- suggestion: object. One suggested set of phrases for a cluster of one model router's traffic.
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

## GET /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}: responses (cont. 2)

  - created_at: string (date-time)
  - updated_at: string (date-time)
- examples: array of object
  - log_id: string
  - text: string. The request text as the router embedded it. Absent for a log that was deleted, hides its content, or is outside the caller's access.

Response 404: The model router is not saved, or it has no suggestion with this id. Schema: BifrostError

Response 500: The suggestion or its examples could not be read. Schema: BifrostError

Response 503: Phrase suggestions are not available (no log store, or the routing plugin is not loaded), or the model router is saved but not loaded. Schema: BifrostError

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status

Accept, dismiss or reopen a phrase suggestion

Records the user's call on a suggestion. An open suggestion can be accepted or dismissed; either can be reopened. Accepting only records the decision: it does not change the phrase bank, so its phrases are served only once they are added to the bank, with POST /api/routing/model-routers/{router_id}/phrases or a router update. Later runs leave accepted and dismissed suggestions as they are and spend no model call on them, so the call sticks. Superseded is set by runs and cannot be changed here.

Operation ID: updateComplexitySuggestionStatus. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
| suggestion_id | path | yes | string |  |

## PUT /api/routing/model-routers/{router_id}/suggestions/{suggestion_id}/status: request body

Required: yes.

Content type: application/json. Schema: object

- status: string, required. accepted or dismissed from open; open again from either.. One of: open, accepted, dismissed
