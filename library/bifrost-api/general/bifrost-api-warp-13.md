---
title: "Warp: POST /api/warp/log-index/topics/cancel: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: POST /api/warp/log-index/topics/cancel: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-12.md
  - by-subject/bifrost-api/general/bifrost-api-warp-14.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: POST /api/warp/log-index/topics/cancel: responses.

## POST /api/warp/log-index/topics/cancel: responses

Response 200: Cancelled or already-terminal job

Content type: application/json. Schema: WarpTopicsStatus
A topic clustering job. It shares the backfill's counters, which mean something different here: see each field.

## POST /api/warp/log-index/topics/cancel: responses (cont. 1)

- id: string
- status: string, required. One of: idle, pending, running, cancelling, completed, failed, cancelled
- start_time: string (date-time)
- end_time: string (date-time)
- total: integer (int64), required. Requests read from the window so far. Equal to scanned.
- scanned: integer (int64), required. Requests read from the window. Every model call is one request.
- indexed: integer (int64), required. Topics written.
- skipped: integer (int64), required. Requests that were indexed but are no longer in the log store, so they were clustered but could not be filed under a topic.
- failed: integer (int64), required. Topics whose name fell back to their most common words because the model could not be reached.
- clustered: integer (int64). Requests that were clustered.
- assigned: integer (int64). Requests given to the nearest topic after clustering stopped. Omitted when a run clustered everything it read.
- unassigned: integer (int64). Requests that ended in no topic.
- capped: boolean. Set when a run stopped at a read limit before the end of the window. Runs read the whole window, so this is not set.
- merged: integer (int64). Clusters folded into another for being near-duplicates.
- merged_by_name: integer (int64). Clusters joined after naming because they were given the same name.
- themes: integer (int64). How many themes the active topics were grouped into once the run had written its topics. Omitted when there were too few topics to group, or the grouping could not run (see last_error).
- merge_threshold: number (double). The similarity at or above which two clusters were merged, derived from the run's own clusters. Omitted when the run had nothing to derive one from.
- topics: array of WarpTopicSummary. The topics the run wrote, in the order they were written.
  - label: string, required. The topic's name.
  - size: integer (int64), required. Requests in the topic.

## POST /api/warp/log-index/topics/cancel: responses (cont. 2)

  - cohesion: number (double), required. How alike the topic's requests are, from 0 to 1: their average similarity to the topic's centre.
- last_error: string
- message: string
- created_at: string (date-time)
- started_at: string (date-time)
- completed_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: The background job runner or the job store is unavailable. Cancelling needs both: the runner to stop the work, the store to record it.

## GET /api/warp/log-index/topics/status

Read Warp topic clustering progress

Returns the job named by id, else the one in flight, else the latest
of any status, so a reloaded page still shows how the last run ended.
A latest run under an embedding model other than the configured one is
not returned: its topics are not the ones Warp reads, so the status is
idle.

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: getWarpTopicClusteringStatus. Auth: ManagementBearerAuth.

## GET /api/warp/log-index/topics/status: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | query | no | string |  |

## GET /api/warp/log-index/topics/status: responses

Response 200: Current job, or an idle status when no run has been started under the configured embedding model

Content type: application/json. Schema: WarpTopicsStatus
A topic clustering job. It shares the backfill's counters, which mean something different here: see each field.
