---
title: "Async Jobs: POST /v1/async/responses: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/responses: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-61.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-63.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/responses: request body (cont. 3).

## POST /v1/async/responses: request body (cont. 3)

  - name: string
  - description: string
  - async: boolean
  - cache_control: CacheControl. Cache control settings for content blocks
    - type: string. One of: ephemeral
    - ttl: string. Time to live (e.g., "1m", "1h")
  - parameters: object
    - type: string
    - description: string
    - required: array of string
    - properties: object
    - enum: array of string
    - additionalProperties: boolean
  - strict: boolean
  - output_schema: object
  - vector_store_ids: array of string
  - filters: object
  - max_num_results: integer
  - ranking_options: object
  - display_height: integer
  - display_width: integer
  - environment: string
  - enable_zoom: boolean
  - search_context_size: string
  - user_location: object
  - server_label: string
  - server_url: string
  - tunnel_id: string
  - allowed_tools: one of: array of string, object
  - authorization: string
  - connector_id: string
  - headers: object, map of string to string
  - require_approval: object
  - server_description: string
  - container: object
  - background: string
  - input_fidelity: string
  - input_image_mask: object
  - moderation: string
  - output_compression: integer
  - output_format: string
  - partial_images: integer
  - quality: string
  - size: string
  - format: object
- truncation: string

## POST /v1/async/responses: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

## POST /v1/async/responses: responses (cont. 1)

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
