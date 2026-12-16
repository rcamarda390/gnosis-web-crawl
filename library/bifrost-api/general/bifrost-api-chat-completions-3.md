---
title: "Chat Completions: POST /v1/chat/completions: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Chat Completions: POST /v1/chat/completions: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-chat-completions.md
  - by-subject/bifrost-api/general/bifrost-api-chat-completions-2.md
  - by-subject/bifrost-api/general/bifrost-api-chat-completions-4.md
---

# Chat Completions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Chat Completions: POST /v1/chat/completions: responses (cont. 1).

## POST /v1/chat/completions: responses (cont. 1)

- id: string
- choices: array of object
  - index: integer
  - finish_reason: string
  - log_probs: object
    - content: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
      - top_logprobs: array of object
    - refusal: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
    - text_offset: array of integer
    - token_logprobs: array of number
    - tokens: array of string
    - top_logprobs: array of object, map of string to number
  - text: string. For text completions
  - message: ChatMessage. For non-streaming chat completions
    - (fields of ChatMessage listed above)
  - delta: object. For streaming chat completions
    - role: string
    - content: string
    - refusal: string
    - audio: object
      - id: string
      - data: string
      - expires_at: integer
      - transcript: string
    - reasoning: string
    - reasoning_details: array of object
      - id: string
      - index: integer
      - type: string. One of: reasoning.summary, reasoning.encrypted, reasoning.text
      - summary: string
      - text: string
      - signature: string
      - data: string
    - tool_calls: array of object
      - index: integer
      - type: string
      - id: string
      - function: object, required
- created: integer
- model: string
- object: string
- service_tier: string
- system_fingerprint: string
- usage: BifrostLLMUsage. Token usage information
  - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
  - prompt_tokens_details: ChatPromptTokensDetails
    - text_tokens: integer
    - audio_tokens: integer
    - image_tokens: integer

## POST /v1/chat/completions: responses (cont. 2)

    - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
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
      - num_requests: integer. Number of billable web search calls.
  - cost: BifrostCost. Cost breakdown for the request
    - input_tokens_cost: number
    - output_tokens_cost: number
    - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
    - citation_tokens_cost: number. Cost for citation tokens
    - search_queries_cost: number. Cost for web search queries
    - request_cost: number
    - total_cost: number
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
