---
title: "Chat Completions: POST /v1/chat/completions: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Chat Completions: POST /v1/chat/completions: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-chat-completions.md
  - by-subject/bifrost-api/general/bifrost-api-chat-completions-5.md
---

# Chat Completions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Chat Completions: POST /v1/chat/completions: responses (cont. 7).

## POST /v1/chat/completions: responses (cont. 7)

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
- usage: BifrostLLMUsage. Token usage information
  - (fields of BifrostLLMUsage listed above)
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

## POST /v1/chat/completions: responses (cont. 8)

Response 400: Bad request. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError

Response 500: Internal server error. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError
