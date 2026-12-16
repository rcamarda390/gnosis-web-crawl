---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-6.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-8.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: request body (cont. 2).

## POST /openai/openai/deployments/{deployment-id}/chat/completions: request body (cont. 2)

  - custom: object
    - format: object
      - type: string, required
      - grammar: object
  - cache_control: CacheControl. Cache control settings for content blocks
    - type: string. One of: ephemeral
    - ttl: string. Time to live (e.g., "1m", "1h")
- tool_choice: one of: string, object
  - variant 2: object
    - type: string, required. One of: none, any, required, function, allowed_tools, custom
    - function: object
      - name: string, required
    - allowed_tools: object
      - mode: string. One of: auto, required
      - tools: array of object
- parallel_tool_calls: boolean
- response_format: object. Format for the response
- reasoning_effort: string. OpenAI reasoning effort level. One of: none, minimal, low, medium, high, xhigh
- service_tier: string
- stream_options: object
  - include_obfuscation: boolean
  - include_usage: boolean
- fallbacks: array of string. Fallback models

## POST /openai/openai/deployments/{deployment-id}/chat/completions: responses

Response 200: Successful response

Content type: application/json. Schema: ChatCompletionResponse

## POST /openai/openai/deployments/{deployment-id}/chat/completions: responses (cont. 1)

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
    - role: string, required. One of: assistant, user, system, tool, developer
    - name: string
    - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - tool_call_id: string. For tool messages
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
    - annotations: array of object
      - type: string
      - url_citation: object
    - tool_calls: array of object
      - index: integer
      - type: string
      - id: string
      - function: object, required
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
