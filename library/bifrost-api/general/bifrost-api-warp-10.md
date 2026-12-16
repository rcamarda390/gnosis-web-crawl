---
title: "Warp: GET /api/warp/log-index/backfill/status"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: GET /api/warp/log-index/backfill/status."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-9.md
  - by-subject/bifrost-api/general/bifrost-api-warp-11.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: GET /api/warp/log-index/backfill/status.

## GET /api/warp/log-index/backfill/status

Read Warp log embedding backfill progress

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: getWarpLogEmbeddingBackfillStatus. Auth: ManagementBearerAuth.

### GET /api/warp/log-index/backfill/status: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | query | no | string |  |

### GET /api/warp/log-index/backfill/status: responses

Response 200: Current job, or an idle status when no job is active

Content type: application/json. Schema: WarpBackfillStatus

- id: string
- status: string, required. One of: idle, pending, running, completed, failed, cancelled
- start_time: string (date-time)
- end_time: string (date-time)
- total: integer (int64), required
- scanned: integer (int64), required
- indexed: integer (int64), required
- skipped: integer (int64), required
- failed: integer (int64), required
- embedding_tokens: integer (int64). Tokens consumed by the job's embedding calls so far, across resumes of the same checkpoint.
- embedding_cost: number (double). USD cost of the job's embedding calls so far, across resumes of the same checkpoint. Omitted when the deployment has no model catalog to price it.
- last_error: string
- message: string
- created_at: string (date-time)
- started_at: string (date-time)
- completed_at: string (date-time)

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: The backfill job store is unavailable. This route does not need the job runner: it only reads job state.

## GET /api/warp/log-index/status

Read Warp semantic search index status

A read-only summary for the chat panel: whether semantic log search is
usable, and the latest backfill's progress when one exists. last_error
on the backfill is returned only to the local admin, since the provider's
error text can name endpoints and models.

Enterprise RBAC: requires WarpSession View.

Operation ID: getWarpLogIndexStatus. Auth: ManagementBearerAuth.

## GET /api/warp/log-index/status: responses

Response 200: Index status

Content type: application/json. Schema: WarpLogIndexStatus
