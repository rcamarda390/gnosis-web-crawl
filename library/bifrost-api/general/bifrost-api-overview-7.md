---
title: "Bifrost API overview: ManagementErrorResponse (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: ManagementErrorResponse (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-6.md
  - by-subject/bifrost-api/general/bifrost-api-overview-8.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: ManagementErrorResponse (cont. 3).

## ManagementErrorResponse (cont. 3)

    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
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
      - text_tokens: integer
      - audio_tokens: integer
      - image_tokens: integer
      - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).

## ManagementErrorResponse (cont. 4)

      - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
    - completion_tokens: integer. Number of output/completion tokens generated.
    - completion_tokens_details: ChatCompletionTokensDetails
      - text_tokens: integer
      - accepted_prediction_tokens: integer
      - audio_tokens: integer
      - citation_tokens: integer
      - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
      - reasoning_tokens: integer
      - image_tokens: integer
      - rejected_prediction_tokens: integer
    - total_tokens: integer
    - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - web_search: object
    - cost: BifrostCost. Cost breakdown for the request
      - input_tokens_cost: number
      - output_tokens_cost: number
      - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
      - citation_tokens_cost: number. Cost for citation tokens
      - search_queries_cost: number. Cost for web search queries
      - request_cost: number
      - total_cost: number
