---
title: "Async Jobs: POST /v1/async/embeddings: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/embeddings: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-24.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-26.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/embeddings: request body (cont. 2).

## POST /v1/async/embeddings: request body (cont. 2)

- encoding_format: string. One of: float, base64
- dimensions: integer
- task_type: string. Intended downstream task (Gemini/Vertex text embeddings, e.g. RETRIEVAL_QUERY)
- title: string. Optional document title used alongside task_type=RETRIEVAL_DOCUMENT
- auto_truncate: boolean. Truncate inputs longer than the model's limit instead of erroring (Vertex text embeddings)

## POST /v1/async/embeddings: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

## POST /v1/async/embeddings: responses (cont. 1)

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
