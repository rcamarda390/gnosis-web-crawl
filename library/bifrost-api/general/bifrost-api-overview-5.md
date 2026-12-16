---
title: "Bifrost API overview: BifrostError (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: BifrostError (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-4.md
  - by-subject/bifrost-api/general/bifrost-api-overview-6.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: BifrostError (cont. 4).

## BifrostError (cont. 4)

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

## CohereError

- type: string. Error type
- message: string. Error message
- code: string. Optional error code

## GeminiError

- error: object
  - code: integer
  - message: string
  - status: string
  - details: array of object
    - @type: string. Type identifier for the error details
    - fieldViolations: array of object
      - description: string

## ManagementErrorResponse

Error response from Bifrost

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
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
    - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
