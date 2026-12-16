---
title: "Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-9.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-11.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 1).

## GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 1)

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

## GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 2)

      - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - primary_model: string. The primary attempt's model. Set only when a fallback ran.
      - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - requested_model: string. Model the caller asked for, before anything changed it
      - server_side_fallback_model: string. Model that answered when Anthropic switched models inside one call
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
