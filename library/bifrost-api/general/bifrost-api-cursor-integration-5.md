---
title: "Cursor Integration: POST /cursor/v1/chat/completions: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/v1/chat/completions: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-4.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-6.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/v1/chat/completions: request body (cont. 3).

## POST /cursor/v1/chat/completions: request body (cont. 3)

  - size: string
  - format: object
- top_p: number
- truncation: string. One of: auto, disabled
- user: string
- fallbacks: array of string

## POST /cursor/v1/chat/completions: responses

Response 200: Successful response

Content type: application/json. Schema: ChatCompletionResponse

## POST /cursor/v1/chat/completions: responses (cont. 1)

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
