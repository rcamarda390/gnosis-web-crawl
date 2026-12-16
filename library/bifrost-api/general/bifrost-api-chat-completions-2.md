---
title: "Chat Completions: POST /v1/chat/completions: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Chat Completions: POST /v1/chat/completions: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-chat-completions.md
  - by-subject/bifrost-api/general/bifrost-api-chat-completions-3.md
---

# Chat Completions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Chat Completions: POST /v1/chat/completions: request body (cont. 2).

## POST /v1/chat/completions: request body (cont. 2)

  - max_tokens: integer
  - mode: string. OpenAI GPT-5.6/GPT-6 reasoning mode. On OpenAI and Azure the chat request is served through the Responses API; other providers drop it.. One of: standard, pro
  - summary: string. OpenAI reasoning summary, sent as reasoning.summary when the chat request is served through the Responses API; other providers drop it. Not accepted on the /openai integration routes, where it must go under extra_params with x-bf-passthrough-extra-params.. One of: auto, concise, detailed
- response_format: object. Format for the response
- safety_identifier: string
- service_tier: string
- stream_options: object
  - include_obfuscation: boolean
  - include_usage: boolean
- store: boolean
- temperature: number
- tool_choice: one of: string, object
  - variant 2: object
    - type: string, required. One of: none, any, required, function, allowed_tools, custom
    - function: object
      - name: string, required
    - allowed_tools: object
      - mode: string. One of: auto, required
      - tools: array of object
- tools: array of object
  - type: string, required. One of: function, custom
  - function: object
    - name: string, required
    - description: string
    - parameters: object
      - type: string
      - description: string
      - required: array of string
      - properties: object
      - enum: array of string
      - additionalProperties: boolean
    - strict: boolean
  - custom: object
    - format: object
      - type: string, required
      - grammar: object
  - cache_control: CacheControl. Cache control settings for content blocks
    - type: string. One of: ephemeral
    - ttl: string. Time to live (e.g., "1m", "1h")
- seed: integer. Deterministic sampling seed
- top_p: number. Nucleus sampling parameter
- top_logprobs: integer. Number of most likely tokens to return at each position
- stop: one of: string, array of string. Up to 4 sequences where the API will stop generating tokens

## POST /v1/chat/completions: request body (cont. 3)

- prediction: object. Predicted output content for the model to reference (OpenAI only). Can reduce latency.
  - type: string. Always "content"
  - content: one of: string, array of object. Predicted content (string or array of content parts)
- prompt_cache_retention: string. Prompt cache retention policy. One of: in_memory, 24h
- web_search_options: object. Web search options for chat completions (OpenAI only)
  - search_context_size: string. Amount of search context to include. One of: low, medium, high
  - user_location: object
    - type: string. Location type (e.g., "approximate")
    - approximate: object
      - city: string
      - country: string. Two-letter ISO country code (e.g., "US")
      - region: string. Region or state (e.g., "California")
      - timezone: string. IANA timezone (e.g., "America/Los_Angeles")
- truncation: string
- user: string
- verbosity: string. One of: low, medium, high

## POST /v1/chat/completions: responses

Response 200: Successful response. Headers: x-bifrost-cache-hit, x-bifrost-cache-hit-latency-ms, x-bifrost-cache-hit-type, x-bifrost-cache-id, x-bifrost-cache-input-tokens, x-bifrost-cache-model-used, x-bifrost-cache-provider-used, x-bifrost-cache-requested-model, x-bifrost-cache-requested-provider, x-bifrost-cache-similarity, x-bifrost-cache-threshold, x-bifrost-fallback-index, x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-bifrost-upstream-latency-ms, x-request-id

Content type: application/json. Schema: ChatCompletionResponse
