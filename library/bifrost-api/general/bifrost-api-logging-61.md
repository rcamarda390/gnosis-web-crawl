---
title: "Logging: GET /api/logs/recalculate-cost/status"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/recalculate-cost/status."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-60.md
  - by-subject/bifrost-api/general/bifrost-api-logging-62.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/recalculate-cost/status.

## GET /api/logs/recalculate-cost/status

Get log cost recalculation status

Returns the current status of a log cost recalculation job.
When id is omitted, the current in-flight job is returned, or idle when no job is running.

Operation ID: getRecalculateCostStatus. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/logs/recalculate-cost/status: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | query | no | string | Optional recalculation job ID to fetch |

### GET /api/logs/recalculate-cost/status: responses

Response 200: Recalculation job status

Content type: application/json. Schema: RecalculateCostResponse
Recalculate cost job status

- id: string. Background job ID
- status: string. Current job status. One of: pending, running, completed, failed, cancelled, idle
- total: integer (int64). Total matching logs queued for recalculation
- processed: integer (int64). Logs processed so far
- updated: integer (int64). Logs updated with new costs
- skipped: integer (int64). Logs skipped during processing
- unpriceable: integer (int64). Subset of skipped logs whose pricing inputs could not be recovered, so their existing cost was left unchanged.
- message: string. Optional progress message
- last_error: string. Last error encountered by the job
- started_at: string (date-time). Job start time
- updated_at: string (date-time). Last status update time

Response 404: Recalculation job not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Background job runner is not available. Schema: BifrostError

## GET /api/logs/search

Search logged conversations by meaning

Finds logged conversations whose content means something close to a
query, such as "users asking for a refund", using the embedding index
Warp keeps of your logs. Use it for topics, complaints and intents that
no exact filter captures; for an exact phrase, getLogs with
content_search is cheaper.

Pass up to 5 phrasings of the same idea as repeated query parameters:
each is embedded and searched, and a log scores by its best match across
them, so varied wording raises recall. Each call costs one embedding
request per phrasing.

The other parameters are the log filters search by meaning can apply:
time range, providers, models, status, virtual keys, users, teams,
customers, business units, apps, latency, cost, session and
content_search. Any other log filter is refused with 400 rather than
ignored. Every match is
reloaded through the log store, so a caller sees only the logs they may
see. Rows are a compact projection with a content preview; fetch a full
row with getLogById.

Scores are Warp similarity on a 0-1 scale, (1 + cosine) / 2, so 0.5 is
unrelated and 1 is identical. Only rows scoring at or above threshold
(Warp's configured threshold, on the same scale) are returned, and a
score does not by itself say a row is on topic: judge rows by their
content. An empty
result means nothing scored above the threshold, not that the topic never
came up; sample with getLogs before concluding that.

Requires Warp to be enabled with an embedding model, and its log index
to be filled. Otherwise the route returns 503.

Operation ID: searchLogs. Auth: ManagementBearerAuth or BasicAuth.
