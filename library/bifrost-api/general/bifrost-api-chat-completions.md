---
title: "Chat Completions"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Chat Completions."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-chat-completions-2.md
---

# Chat Completions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#chat-completions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Chat Completions.

Chat-based text generation

Operations: 1.

## POST /v1/chat/completions

Create a chat completion

Creates a completion for the provided messages. Supports streaming via SSE.

Operation ID: createChatCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/chat/completions: request body

Required: yes.

Content type: application/json. Schema: ChatCompletionRequest

## POST /v1/chat/completions: request body (cont. 1)

- model: string, required. Model in provider/model format (e.g., openai/gpt-4)
- messages: array of ChatMessage, required. List of messages in the conversation
  - role: string, required. One of: assistant, user, system, tool, developer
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
- fallbacks: array of string. Fallback models in provider/model format
- stream: boolean. Whether to stream the response
- frequency_penalty: number
- logit_bias: object, map of string to number
- logprobs: boolean
- max_completion_tokens: integer
- metadata: object
- modalities: array of string
- parallel_tool_calls: boolean
- presence_penalty: number
- prompt_cache_key: string
- reasoning: object
  - effort: string. Reasoning effort level. One of: none, minimal, low, medium, high, xhigh
