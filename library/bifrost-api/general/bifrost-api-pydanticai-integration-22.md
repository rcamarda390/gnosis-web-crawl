---
title: "PydanticAI Integration: POST /pydanticai/v1/audio/transcriptions: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/audio/transcriptions: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-21.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-23.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/audio/transcriptions: responses (cont. 5).

## POST /pydanticai/v1/audio/transcriptions: responses (cont. 5)

- type: string. One of: transcript.text.delta, transcript.text.done
- delta: string
- logprobs: array of object
  - token: string
  - logprob: number
  - bytes: array of integer
- text: string
- usage: object
  - type: string. One of: tokens, duration
  - input_tokens: integer
  - input_token_details: object
    - text_tokens: integer
    - audio_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
  - seconds: integer
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /pydanticai/v1/chat/completions

Chat completions (PydanticAI - OpenAI format)

Creates a chat completion using OpenAI-compatible format via PydanticAI.

Operation ID: pydanticaiOpenAIChatCompletions. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /pydanticai/v1/chat/completions: request body

Required: yes.

Content type: application/json. Schema: OpenAIChatRequest

## POST /pydanticai/v1/chat/completions: request body (cont. 1)

- model: string, required. Model identifier (e.g., gpt-4, gpt-3.5-turbo)
- messages: array of OpenAIMessage, required. List of messages in the conversation
  - role: string, required. One of: system, user, assistant, tool, developer
  - name: string
  - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - variant 2: array of object
      - type: string, required. One of: text, image_url, input_audio, file, refusal
      - text: string
      - refusal: string
      - image_url: object
      - input_audio: object
      - file: object
      - cache_control: CacheControl. Cache control settings for content blocks
  - tool_call_id: string. For tool messages
  - refusal: string
  - reasoning: string
  - annotations: array of object
    - type: string
    - url_citation: object
      - start_index: integer
      - end_index: integer
      - title: string
      - url: string
      - sources: object
      - type: string
  - tool_calls: array of object
    - index: integer
    - type: string
    - id: string
    - function: object, required
      - name: string
      - arguments: string
- stream: boolean. Whether to stream the response
- max_tokens: integer. Maximum tokens to generate (legacy, use max_completion_tokens)
- max_completion_tokens: integer. Maximum tokens to generate
- temperature: number
- top_p: number
- frequency_penalty: number
- presence_penalty: number
- logit_bias: object, map of string to number
- logprobs: boolean
- top_logprobs: integer
- n: integer
- stop: one of: string, array of string
- seed: integer
- user: string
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

## POST /pydanticai/v1/chat/completions: request body (cont. 2)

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
