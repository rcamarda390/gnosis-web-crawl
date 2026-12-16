---
title: "Async Jobs: POST /v1/async/completions: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/completions: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-18.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-20.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/completions: request body.

## POST /v1/async/completions: request body

Required: yes.

Content type: application/json. Schema: TextCompletionRequest

- model: string, required. Model in provider/model format
- prompt: one of: string, array of string, required. Prompt input - can be a string or array of strings
- fallbacks: array of string
- stream: boolean
- best_of: integer
- echo: boolean
- frequency_penalty: number
- logit_bias: object, map of string to number
- logprobs: integer
- max_tokens: integer
- n: integer
- presence_penalty: number
- seed: integer
- stop: array of string
- suffix: string
- temperature: number
- top_p: number
- user: string

## POST /v1/async/completions: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

## POST /v1/async/completions: responses (cont. 1)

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
