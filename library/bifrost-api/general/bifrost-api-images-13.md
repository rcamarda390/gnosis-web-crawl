---
title: "Images: POST /v1/images/generations: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/generations: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-12.md
  - by-subject/bifrost-api/general/bifrost-api-images-14.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/generations: responses (cont. 8).

## POST /v1/images/generations: responses (cont. 8)

    - key_statuses: array of object. Per-key results, for requests that ran on every key such as listing models
      - key_id: string
      - status: string. One of: success, list_models_failed
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - error: BifrostError. Error response from Bifrost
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

## POST /v1/images/generations: responses (cont. 9)

      - subject_token_missing: boolean. token_exchange only. True when there was nothing to exchange, including when the caller's Bifrost sign-in has expired; message says which
      - exchange_error: string. token_exchange only. The identity provider's error code and description when it refused the exchange
    - billed_usage: BifrostLLMUsage. Token usage information
      - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
      - prompt_tokens_details: ChatPromptTokensDetails
      - completion_tokens: integer. Number of output/completion tokens generated.
      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/images/variations

Create Variation

Creates variations of an image. Request must be sent as multipart/form-data with model and image (or image[]).
Does not support streaming.

Operation ID: imageVariation. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.
