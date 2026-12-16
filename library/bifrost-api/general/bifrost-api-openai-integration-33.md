---
title: "OpenAI Integration: GET /openai/v1/batches: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/batches: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-32.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-34.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/batches: responses.

## GET /openai/v1/batches: responses

Response 200: Successful response

Content type: application/json. Schema: BatchListResponse

- object: string
- data: array of BatchRetrieveResponse
  - id: string
  - object: string
  - endpoint: string
  - input_file_id: string
  - completion_window: string
  - status: string. One of: validating, failed, in_progress, finalizing, completed, expired, cancelling, canceled, ended
  - request_counts: object
    - total: integer
    - completed: integer
    - failed: integer
    - succeeded: integer
    - expired: integer
    - canceled: integer
    - pending: integer
  - metadata: object, map of string to string
  - created_at: integer (int64)
  - expires_at: integer (int64)
  - in_progress_at: integer (int64)
  - finalizing_at: integer (int64)
  - completed_at: integer (int64)
  - failed_at: integer (int64)
  - expired_at: integer (int64)
  - cancelling_at: integer (int64)
  - cancelled_at: integer (int64)
  - output_file_id: string
  - error_file_id: string
  - errors: object
    - object: string
    - data: array of object
      - code: string
      - message: string
      - param: string
      - line: integer
  - processing_status: string
  - results_url: string
  - archived_at: integer (int64)
  - operation_name: string
  - done: boolean
  - progress: integer
  - extra_fields: BifrostResponseExtraFields. Additional fields included in responses
    - request_type: string. Type of request that was made
    - pricing_request_type: string. Request type used for pricing, when it differs from request_type
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.

## GET /openai/v1/batches: responses (cont. 1)

      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string. Model sent to that provider
      - key: string. Name of the stored key used, never its ID or secret
      - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
      - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - primary_model: string. The primary attempt's model. Set only when a fallback ran.
      - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - requested_model: string. Model the caller asked for, before anything changed it
