---
title: "Logging: POST /api/logs/recalculate-cost: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: POST /api/logs/recalculate-cost: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-59.md
  - by-subject/bifrost-api/general/bifrost-api-logging-61.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: POST /api/logs/recalculate-cost: responses.

## POST /api/logs/recalculate-cost: responses

Response 202: Cost recalculation job accepted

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

Response 400: Bad request. Schema: BifrostError

Response 409: A recalculation job is already running. Schema: RecalculateCostResponse

Response 500: Internal server error. Schema: BifrostError

Response 503: Background job runner is not available. Schema: BifrostError

## POST /api/logs/recalculate-cost/cancel

Cancel log cost recalculation

Cancels the recalculation job selected by id, or the current in-flight recalculation
when id is omitted. Cancellation stops further batches; cost updates already committed
to log records are retained and are not rolled back. Logs that the job has not processed
remain unchanged.

The response uses the same job-status shape as the status endpoint and includes the
partial progress recorded at the time of the response. The worker may still be unwinding,
so poll the status endpoint with the returned id to obtain its final counters. If the
selected job has already reached a terminal state, the endpoint returns it unchanged.

Operation ID: cancelRecalculateCost. Auth: ManagementBearerAuth.

## POST /api/logs/recalculate-cost/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | query | no | string | Optional recalculation job ID. Omit to cancel the current in-flight recalculation. |

## POST /api/logs/recalculate-cost/cancel: responses

Response 200: Recalculation cancellation accepted, or the selected job was already terminal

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

Response 400: The supplied job ID belongs to a different background-job type. Schema: BifrostError

Response 404: The requested job was not found, or there is no in-flight recalculation to cancel. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Background job runner is not available. Schema: BifrostError
