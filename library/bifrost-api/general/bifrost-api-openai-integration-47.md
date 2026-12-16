---
title: "OpenAI Integration: POST /openai/v1/chat/completions: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/chat/completions: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-46.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-48.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/chat/completions: responses (cont. 7).

## POST /openai/v1/chat/completions: responses (cont. 7)

  - snippet: string
  - source: string
- videos: array of PerplexityVideoResult
  - url: string
  - thumbnail_url: string
  - thumbnail_width: integer
  - thumbnail_height: integer
  - duration: number
- citations: array of string
Content type: text/event-stream. Schema: object
Streaming chat completion response (SSE format)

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

Response 400: Bad request. Schema: BifrostError

## POST /openai/v1/chat/completions: responses (cont. 8)

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/completions

Create text completion (OpenAI format)

Creates a text completion using OpenAI-compatible format.
This is the legacy completions API.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/completions).

Operation ID: openaiCreateTextCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/completions: request body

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

## POST /openai/v1/completions: responses

Response 200: Successful response

Content type: application/json. Schema: TextCompletionResponse
