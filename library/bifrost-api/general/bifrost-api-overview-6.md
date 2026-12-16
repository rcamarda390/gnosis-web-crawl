---
title: "Bifrost API overview: ManagementErrorResponse (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: ManagementErrorResponse (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-5.md
  - by-subject/bifrost-api/general/bifrost-api-overview-7.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: ManagementErrorResponse (cont. 1).

## ManagementErrorResponse (cont. 1)

    - primary_model: string. The primary attempt's model. Set only when a fallback ran.
    - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - requested_model: string. Model the caller asked for, before anything changed it
    - server_side_fallback_model: string. Model that answered when Anthropic switched models inside one call
  - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - (fields of ModelProvider listed above)
  - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
  - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
  - request_type: string
  - mcp_request_type: string
  - a2a_request_type: string. Agent Gateway operation, for A2A errors
  - a2a_agent_name: string

## ManagementErrorResponse (cont. 2)

  - error_type: string. Normalized, low-cardinality classification of why the request failed, declared by whichever component refused it. Prefixed by fault domain (caller_, policy_, provider_, bifrost_). Absent on failures that were not classified at source.
  - retry_after_ms: integer (int64). The provider's hint for how long to wait before retrying, in milliseconds, read from its retry-after-ms or Retry-After header or its google.rpc.RetryInfo error detail, and clamped to between 1000 and 300000. Absent when the provider gave no explicit hint.
  - raw_request: any. Raw provider request, when raw request capture is enabled
  - raw_response: any. Raw provider response, when raw response capture is enabled
  - converted_request_type: string
  - dropped_compat_plugin_params: array of string
  - latency: integer (int64). Latency in milliseconds
  - key_statuses: array of object. Per-key results, for requests that ran on every key such as listing models
    - key_id: string
    - status: string. One of: success, list_models_failed
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - error: BifrostError. Error response from Bifrost
      - (recursive: BifrostError)
  - fallback_attempts: array of object. Set when the primary and every fallback failed and the primary's error was returned: what became of each fallback, in chain order. A fallback refused before reaching its provider (for example by a virtual key that does not allow it) is only visible here.
