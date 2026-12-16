---
title: "PydanticAI Integration: POST /pydanticai/v1/chat/completions: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/chat/completions: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-26.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-28.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/chat/completions: responses (cont. 8).

## POST /pydanticai/v1/chat/completions: responses (cont. 8)

Response 500: Internal server error. Schema: BifrostError

## POST /pydanticai/v1/completions

Text completions (PydanticAI - OpenAI format)

Creates a text completion using OpenAI-compatible format via PydanticAI.
This is the legacy completions API.

Operation ID: pydanticaiOpenAITextCompletions. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /pydanticai/v1/completions: request body

Required: yes.

Content type: application/json. Schema: OpenAITextCompletionRequest

- model: string, required. Model identifier
- prompt: one of: string, array of string, required. The prompt(s) to generate completions for
- stream: boolean. Whether to stream the response
- max_tokens: integer
- temperature: number
- top_p: number
- frequency_penalty: number
- presence_penalty: number
- logit_bias: object, map of string to number
- logprobs: integer
- n: integer
- stop: one of: string, array of string
- suffix: string
- echo: boolean
- best_of: integer
- user: string
- seed: integer
- fallbacks: array of string

## POST /pydanticai/v1/completions: responses

Response 200: Successful response

Content type: application/json. Schema: TextCompletionResponse

## POST /pydanticai/v1/completions: responses (cont. 1)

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
