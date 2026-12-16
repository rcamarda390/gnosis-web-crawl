---
title: "Warp: POST /api/warp/log-index/topics: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: POST /api/warp/log-index/topics: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-11.md
  - by-subject/bifrost-api/general/bifrost-api-warp-13.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: POST /api/warp/log-index/topics: responses.

## POST /api/warp/log-index/topics: responses

Response 202: Topic clustering accepted

Content type: application/json. Schema: WarpTopicsStatus
A topic clustering job. It shares the backfill's counters, which mean something different here: see each field.

## POST /api/warp/log-index/topics: responses (cont. 1)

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

## POST /api/warp/log-index/topics: responses (cont. 2)

  - cohesion: number (double), required. How alike the topic's requests are, from 0 to 1: their average similarity to the topic's centre.
- last_error: string
- message: string
- created_at: string (date-time)
- started_at: string (date-time)
- completed_at: string (date-time)

Response 400: The request body is malformed JSON, start_time or end_time is missing or not an RFC3339 timestamp, or the time range is invalid - end_time must be after start_time.. Schema: BifrostError

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 409: A topic clustering run, or a discovery of new topics, is already active, and the body is that job, so a client can show its progress instead of reporting a bare conflict. Or the configured embedding model already has topics, which keep themselves up to date, and the body is an error saying so.. Schema: one of: WarpTopicsStatus, BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: The background job runner or the job store is unavailable, or Warp itself cannot prepare the job - no usable configuration (including no embedding provider or model; topics are computed in the embedding space the logs were indexed with, so a run cannot start without one), or no vector store to read from.

## POST /api/warp/log-index/topics/cancel

Cancel Warp topic clustering

Stops the job named by id, else the one in flight. A cancelled run
leaves the previous topics in place.

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: cancelWarpTopicClustering. Auth: ManagementBearerAuth.

## POST /api/warp/log-index/topics/cancel: request body

Required: no.

Content type: application/json. Schema: object

- id: string
