---
title: "PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-44.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-46.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: responses (cont. 2).

## POST /pydanticai/v1/responses/input_tokens: responses (cont. 2)

      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
    - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - primary_model: string. The primary attempt's model. Set only when a fallback ran.
    - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - requested_model: string. Model the caller asked for, before anything changed it
    - server_side_fallback_model: string. Model that answered when Anthropic switched models inside one call
  - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - (fields of ModelProvider listed above)

## POST /pydanticai/v1/responses/input_tokens: responses (cont. 3)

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
  - routing_metadata: object. Billable internal calls the routing plugin made while classifying the request's complexity
    - calls: array of object
      - request_type: string
      - provider_used: string
      - model_used: string
      - input_tokens: integer
      - output_tokens: integer
      - count_toward_budgets: boolean
  - guardrail_debug: BifrostGuardrailMetadata. Guardrail judge calls and matches recorded for a request.
    - judge_calls: array of BifrostGuardrailJudgeCall. Billable guardrail judge invocations (LLM-backed guardrail providers)
      - phase: string
      - rule_id: integer
      - rule_name: string
      - guardrail_name: string
