---
title: "Async Jobs: GET /v1/async/completions/{job_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/completions/{job_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-23.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-25.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/completions/{job_id}: responses (cont. 5).

## GET /v1/async/completions/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError

## POST /v1/async/embeddings

Create async embedding

Submits an embedding request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.

Operation ID: createAsyncEmbedding. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/embeddings: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |
| x-bf-async-webhook | header | no | string | Name of a registered webhook endpoint to notify when this job reaches a terminal state (completed or failed). The endpoint must already exist and be enabled; otherwise the submission is rejected with HTTP 400. If the endpoint is not subscribed to the resulting event, the job still completes normally but no delivery is enqueued. When omitted, no webhook is sent for the job and results are retrieved by polling. See the Webhooks management API to register endpoints. |

## POST /v1/async/embeddings: request body

Required: yes.

Content type: application/json. Schema: EmbeddingRequest

## POST /v1/async/embeddings: request body (cont. 1)

- model: string, required. Model in provider/model format
- input: one of: string, array of string, array of integer, array of array of integer, array of one of: array of one of: any, any, any, any, any, any, object, required. Text, pre-tokenized input, or multimodal content
  - variant 1: string. A single text to embed
  - variant 2: array of string. Several texts, one embedding each
  - variant 3: array of integer. A single pre-tokenized input (OpenAI-compatible providers only)
  - variant 4: array of array of integer. Several pre-tokenized inputs (OpenAI-compatible providers only)
  - variant 5: array of one of: array of one of: any, any, any, any, any, any, object. Multimodal form. Each element is one input item and normally produces one embedding; the parts inside an item are aggregated into that single vector. Vertex multimodalembedding@001 instead returns one vector per modality, plus one per video segment when video_config is set. An element may be a bare array of parts, or an object carrying that item's own params.
    - variant 1: array of one of: any, any, any, any, any, any. One content entry - a list of typed parts aggregated into a single embedding
      - type: string, required. One of: text, image, audio, file, video, tokens
      - text: string
      - image: one of: any, any. Exactly one of data or url must be set.
      - audio: one of: any, any. Exactly one of data or url must be set.
      - file: one of: any, any. Exactly one of data or url must be set.
      - video: one of: any, any. Exactly one of data or url must be set.
      - video_config: object. Optional video segment selection, honoured by providers that return per-segment embeddings.
      - tokens: array of integer
    - variant 2: object
      - content: array of one of: any, any, any, any, any, any, required. One content entry - a list of typed parts aggregated into a single embedding
      - params: object
- fallbacks: array of string
