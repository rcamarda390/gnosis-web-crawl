---
title: "Background Jobs"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#background-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Background Jobs."
relates_to:
---

# Background Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#background-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Background Jobs.

Status, progress and cancellation of durable background jobs (cost recalculation, Warp log indexing, and others)

Operations: 2.

## GET /api/sidekiq/jobs

List background jobs

Returns every pending or running background job, plus jobs that reached a
terminal status (completed, failed, cancelled) within the window, newest
first and capped at 50. Jobs of every kind are listed, including ones started
from other features such as log cost recalculation or Warp log indexing.

progress is present only for job kinds that report it; other kinds show
status only. Totals are approximate, so done can differ from total on a
finished job.

Administrators only: the same callers that may manage Warp backfills.

Operation ID: listSidekiqJobs. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/sidekiq/jobs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| since | query | no | string (date-time) | RFC 3339 timestamp. Terminal jobs that finished before it are omitted. Defaults to 24 hours ago. Active jobs are always listed. |

## GET /api/sidekiq/jobs: responses

Response 200: Background jobs

Content type: application/json. Schema: SidekiqJobList

- jobs: array of SidekiqJob, required
  - id: string, required
  - kind: string, required. Job type, for example logs_recalculate_cost or warp_log_embedding_backfill.
  - status: SidekiqJobStatus, required. Lifecycle of a job. completed, failed and cancelled are terminal.. One of: pending, running, completed, failed, cancelled
  - progress: SidekiqJobProgress. Units of work finished out of the approximate total.
    - done: integer (int64), required
    - total: integer (int64), required. Approximate; 0 when the total is unknown.
  - message: string. Human-readable note from the job, when it reports one.
  - last_error: string. Why the job failed, when it did.
  - cancellable: boolean, required. True while the job is pending or running.
  - created_at: string (date-time), required
  - started_at: string (date-time)
  - updated_at: string (date-time), required
  - completed_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/sidekiq/jobs/{id}/cancel

Cancel a background job

Stops a pending or running job. Work the job already committed is kept; a
cancelled job is terminal and is not resumed.

Cancelling an unknown or already finished job is not an error: the response is
{"cancelled": false}. A job running on another node is stopped by that node
at its next heartbeat.

Administrators only.

Operation ID: cancelSidekiqJob. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/sidekiq/jobs/{id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Job ID, as returned by the list endpoint. |

### POST /api/sidekiq/jobs/{id}/cancel: responses

Response 200: Cancellation result

Content type: application/json. Schema: SidekiqJobCancelResponse

- cancelled: boolean, required. True when this call moved the job to cancelled; false when it was unknown or already finished.

Response 400: Bad request. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
