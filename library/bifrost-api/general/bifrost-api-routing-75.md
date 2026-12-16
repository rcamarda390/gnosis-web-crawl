---
title: "Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-74.md
  - by-subject/bifrost-api/general/bifrost-api-routing-76.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 1).

## GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 1)

- router_id: string
- router_version: string. The version the router serves now.
- suggestions: array of object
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

## GET /api/routing/model-routers/{router_id}/suggestions: responses (cont. 2)

  - created_at: string (date-time)
  - updated_at: string (date-time)
- counts: object, map of string to integer. Stored suggestions per status, whatever the filter selected.
- total: integer. Suggestions the status filter selects, across every page.
- limit: integer. Page size served.
- offset: integer. Offset served.
- enabled: boolean
- last_run: object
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
