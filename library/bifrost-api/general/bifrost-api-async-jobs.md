---
title: "Async Jobs"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-2.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs.

Asynchronous job submission and retrieval endpoints

Operations: 22.

## POST /v1/async/audio/speech

Create async speech

Submits a speech synthesis request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.
SSE streaming is not supported for async requests.

Operation ID: createAsyncSpeech. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/audio/speech: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |
| x-bf-async-webhook | header | no | string | Name of a registered webhook endpoint to notify when this job reaches a terminal state (completed or failed). The endpoint must already exist and be enabled; otherwise the submission is rejected with HTTP 400. If the endpoint is not subscribed to the resulting event, the job still completes normally but no delivery is enqueued. When omitted, no webhook is sent for the job and results are retrieved by polling. See the Webhooks management API to register endpoints. |

## POST /v1/async/audio/speech: request body

Required: yes.

Content type: application/json. Schema: SpeechRequest

- model: string, required. Model in provider/model format
- input: string, required. Text to convert to speech
- fallbacks: array of string
- stream_format: string. Set to "sse" to enable streaming. One of: sse
- voice: one of: string, array of object, required
  - variant 2: array of object
    - speaker: string, required
    - voice: string, required
- instructions: string
- response_format: string. One of: mp3, opus, aac, flac, wav, pcm
- speed: number
- language_code: string
- pronunciation_dictionary_locators: array of object
  - pronunciation_dictionary_id: string, required
  - version_id: string
- enable_logging: boolean
- optimize_streaming_latency: boolean
- with_timestamps: boolean

## POST /v1/async/audio/speech: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job
