---
title: "Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-11.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-13.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 5).

## GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError

## POST /v1/async/chat/completions

Create async chat completion

Submits a chat completion request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.
Streaming is not supported for async requests.

Operation ID: createAsyncChatCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/chat/completions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |
| x-bf-async-webhook | header | no | string | Name of a registered webhook endpoint to notify when this job reaches a terminal state (completed or failed). The endpoint must already exist and be enabled; otherwise the submission is rejected with HTTP 400. If the endpoint is not subscribed to the resulting event, the job still completes normally but no delivery is enqueued. When omitted, no webhook is sent for the job and results are retrieved by polling. See the Webhooks management API to register endpoints. |

## POST /v1/async/chat/completions: request body

Required: yes.

Content type: application/json. Schema: ChatCompletionRequest

## POST /v1/async/chat/completions: request body (cont. 1)

- model: string, required. Model in provider/model format (e.g., openai/gpt-4)
- messages: array of ChatMessage, required. List of messages in the conversation
  - role: string, required. One of: assistant, user, system, tool, developer
  - name: string
  - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - variant 2: array of object
      - type: string, required. One of: text, image_url, input_audio, file, refusal
      - text: string
      - refusal: string
      - image_url: object
      - input_audio: object
      - file: object
      - cache_control: CacheControl. Cache control settings for content blocks
  - tool_call_id: string. For tool messages
  - refusal: string
  - audio: object
    - id: string
    - data: string
    - expires_at: integer
    - transcript: string
  - reasoning: string
  - reasoning_details: array of object
    - id: string
    - index: integer
    - type: string. One of: reasoning.summary, reasoning.encrypted, reasoning.text
    - summary: string
    - text: string
    - signature: string
    - data: string
  - annotations: array of object
    - type: string
    - url_citation: object
      - start_index: integer
      - end_index: integer
      - title: string
      - url: string
      - sources: object
      - type: string
  - tool_calls: array of object
    - index: integer
    - type: string
    - id: string
    - function: object, required
      - name: string
      - arguments: string
- fallbacks: array of string. Fallback models in provider/model format
- stream: boolean. Whether to stream the response
- frequency_penalty: number
- logit_bias: object, map of string to number
- logprobs: boolean
- max_completion_tokens: integer
- metadata: object
- modalities: array of string
- parallel_tool_calls: boolean
- presence_penalty: number
- prompt_cache_key: string
- reasoning: object
  - effort: string. Reasoning effort level. One of: none, minimal, low, medium, high, xhigh
