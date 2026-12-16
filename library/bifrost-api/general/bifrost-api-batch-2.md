---
title: "Batch: GET /v1/batches: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Batch: GET /v1/batches: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-batch.md
  - by-subject/bifrost-api/general/bifrost-api-batch-3.md
---

# Batch

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Batch: GET /v1/batches: responses (cont. 1).

## GET /v1/batches: responses (cont. 1)

      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string. Model sent to that provider
      - key: string. Name of the stored key used, never its ID or secret
      - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
      - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - primary_model: string. The primary attempt's model. Set only when a fallback ran.
      - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - requested_model: string. Model the caller asked for, before anything changed it

## GET /v1/batches: responses (cont. 2)

      - server_side_fallback_model: string. Model that answered when Anthropic switched models inside one call
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
    - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
    - latency: integer (int64). Request latency in milliseconds. On a stream each chunk carries its own latency and the last chunk the total.
    - upstream_latency: integer (int64). Milliseconds spent waiting on the provider, summed over every attempt, retry and fallback. Absent when unknown.
    - chunk_index: integer. Index of the chunk for streaming responses, 0 otherwise
    - raw_request: any. Raw provider request, when raw request capture is enabled
    - raw_response: any. Raw provider response, when raw response capture is enabled
    - cache_debug: BifrostCacheDebug
      - cache_hit: boolean
      - cache_id: string
      - hit_type: string
      - requested_provider: string
      - requested_model: string
      - provider_used: string
      - model_used: string
      - input_tokens: integer
      - threshold: number
      - similarity: number
      - cache_hit_latency: integer (int64). Milliseconds spent serving a cache hit. Set only on a hit.
