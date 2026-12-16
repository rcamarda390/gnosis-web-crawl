---
title: "Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-10.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-12.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 3).

## GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 3)

    - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
    - request_type: string
    - mcp_request_type: string
    - a2a_request_type: string. Agent Gateway operation, for A2A errors
    - a2a_agent_name: string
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
      - error: BifrostError. Error response from Bifrost

## GET /v1/async/audio/transcriptions/{job_id}: responses (cont. 4)

    - fallback_attempts: array of object. Set when the primary and every fallback failed and the primary's error was returned: what became of each fallback, in chain order. A fallback refused before reaching its provider (for example by a virtual key that does not allow it) is only visible here.
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string
      - status_code: integer
      - type: string
      - message: string
      - skipped: boolean. The fallback was never attempted (no provider config, or the request type has no fallback support)
    - mcp_auth_required: object. Set when a per-user MCP tool needs the caller to complete an inline auth flow
      - kind: string
      - mcp_client_id: string
      - mcp_client_name: string
      - message: string
      - authorize_url: string
      - session_id: string
      - subject_token_missing: boolean. token_exchange only. True when there was nothing to exchange, including when the caller's Bifrost sign-in has expired; message says which
      - exchange_error: string. token_exchange only. The identity provider's error code and description when it refused the exchange
    - billed_usage: BifrostLLMUsage. Token usage information
      - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
      - prompt_tokens_details: ChatPromptTokensDetails
      - completion_tokens: integer. Number of output/completion tokens generated.
