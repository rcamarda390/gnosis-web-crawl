---
title: "Async Jobs: POST /v1/async/images/generations: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/images/generations: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-40.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-42.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/images/generations: responses (cont. 5).

## POST /v1/async/images/generations: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /v1/async/images/generations/{job_id}

Get async image generation job

Retrieves the status and result of an async image generation job.
Returns HTTP 202 if the job is still pending or processing, HTTP 200 if completed or failed.

Operation ID: getAsyncImageGenerationJob. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/async/images/generations/{job_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| job_id | path | yes | string | The unique identifier of the async job |

## GET /v1/async/images/generations/{job_id}: responses

Response 200: Job completed (successfully or with failure)

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

## GET /v1/async/images/generations/{job_id}: responses (cont. 1)

- id: string, required. Unique identifier for the async job
- status: AsyncJobStatus, required. The status of an async job. One of: pending, processing, completed, failed
- expires_at: string (date-time). When the job result expires and will be cleaned up
- created_at: string (date-time), required. When the job was created
- completed_at: string (date-time). When the job completed (successfully or with failure)
- status_code: integer. HTTP status code of the completed operation
- result: any. The result of the completed operation (shape depends on the request type)
- error: BifrostError. Error response from Bifrost
  - event_id: string
  - type: string
  - is_bifrost_error: boolean
  - status_code: integer
  - error: ErrorField
    - type: string
    - code: string
    - message: string
    - param: string
    - event_id: string
  - extra_fields: BifrostErrorExtraFields
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string. Model sent to that provider
      - key: string. Name of the stored key used, never its ID or secret
      - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
