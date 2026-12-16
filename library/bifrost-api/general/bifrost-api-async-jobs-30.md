---
title: "Async Jobs: GET /v1/async/embeddings/{job_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/embeddings/{job_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-29.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-31.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/embeddings/{job_id}: responses (cont. 5).

## GET /v1/async/embeddings/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError

## POST /v1/async/images/edits

Create async image edit

Submits an image edit request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.
Streaming is not supported for async requests.

Operation ID: createAsyncImageEdit. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/images/edits: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |
| x-bf-async-webhook | header | no | string | Name of a registered webhook endpoint to notify when this job reaches a terminal state (completed or failed). The endpoint must already exist and be enabled; otherwise the submission is rejected with HTTP 400. If the endpoint is not subscribed to the resulting event, the job still completes normally but no delivery is enqueued. When omitted, no webhook is sent for the job and results are retrieved by polling. See the Webhooks management API to register endpoints. |

## POST /v1/async/images/edits: request body

Required: yes.

Content type: application/json. Schema: object
JSON encoding of an image edit. Sources are supplied as an images array, the same nested form /v1/videos/edits uses for its source video. Unrecognised top-level fields are forwarded to the provider as extra params with their JSON types intact, which is what a model's nested tuning object needs (e.g. Runware's settings and providerSettings). To upload the image as a file, post multipart/form-data instead - see ImageEditMultipartRequest.
