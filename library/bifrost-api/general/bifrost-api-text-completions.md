---
title: "Text Completions"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#text-completions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Text Completions."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-text-completions-2.md
---

# Text Completions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#text-completions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Text Completions.

Text completion generation

Operations: 1.

## POST /v1/completions

Create a text completion

Creates a completion for the provided prompt. Supports streaming via SSE.

Operation ID: createTextCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/completions: request body

Required: yes.

Content type: application/json. Schema: TextCompletionRequest

- model: string, required. Model in provider/model format
- prompt: one of: string, array of string, required. Prompt input - can be a string or array of strings
- fallbacks: array of string
- stream: boolean
- best_of: integer
- echo: boolean
- frequency_penalty: number
- logit_bias: object, map of string to number
- logprobs: integer
- max_tokens: integer
- n: integer
- presence_penalty: number
- seed: integer
- stop: array of string
- suffix: string
- temperature: number
- top_p: number
- user: string

## POST /v1/completions: responses

Response 200: Successful response. Headers: x-bifrost-cache-hit, x-bifrost-cache-hit-latency-ms, x-bifrost-cache-hit-type, x-bifrost-cache-id, x-bifrost-cache-input-tokens, x-bifrost-cache-model-used, x-bifrost-cache-provider-used, x-bifrost-cache-requested-model, x-bifrost-cache-requested-provider, x-bifrost-cache-similarity, x-bifrost-cache-threshold, x-bifrost-fallback-index, x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-bifrost-upstream-latency-ms, x-request-id

Content type: application/json. Schema: TextCompletionResponse

## POST /v1/completions: responses (cont. 1)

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
