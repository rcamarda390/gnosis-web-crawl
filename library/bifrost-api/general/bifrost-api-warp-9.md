---
title: "Warp: POST /api/warp/log-index/backfill: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: POST /api/warp/log-index/backfill: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-8.md
  - by-subject/bifrost-api/general/bifrost-api-warp-10.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: POST /api/warp/log-index/backfill: request body.

## POST /api/warp/log-index/backfill: request body

Required: yes.

Content type: application/json. Schema: WarpBackfillRequest

- start_time: string (date-time), required
- end_time: string (date-time), required
- restart: boolean. Discard a resumable checkpoint left by a failed or cancelled run over the same window and scan from the beginning. Omitted, a found checkpoint is resumed automatically.. Default: false

## POST /api/warp/log-index/backfill: responses

Response 202: Backfill accepted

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

Response 400: Bad request. Schema: BifrostError

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 409: A Warp embedding backfill is already active. The body is that job, so a client can show its progress instead of reporting a bare conflict.. Schema: WarpBackfillStatus

Response 500: Internal server error. Schema: BifrostError

Response 503: The background job runner or the backfill job store is unavailable, or Warp itself cannot prepare the job - no usable configuration, or no vector store to index into.

## POST /api/warp/log-index/backfill/cancel

Cancel a Warp log embedding backfill

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: cancelWarpLogEmbeddingBackfill. Auth: ManagementBearerAuth.

### POST /api/warp/log-index/backfill/cancel: request body

Required: no.

Content type: application/json. Schema: object

- id: string

### POST /api/warp/log-index/backfill/cancel: responses

Response 200: Cancelled or already-terminal job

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

Response 400: Bad request. Schema: BifrostError

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: The background job runner or the backfill job store is unavailable. Cancelling needs both: the runner to stop the work, the store to record it.
