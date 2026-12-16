---
title: "OpenAI Integration: POST /openai/v1/completions: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/completions: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-50.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-52.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/completions: responses (cont. 7).

## POST /openai/v1/completions: responses (cont. 7)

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
- model: string
- object: string
- usage: BifrostLLMUsage. Token usage information
  - (fields of BifrostLLMUsage listed above)
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/containers

List containers (OpenAI format)

Lists containers for a provider.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/containers).

Operation ID: openaiListContainers. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /openai/v1/containers: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | no | string | Provider to list containers for (defaults to openai) |
| limit | query | no | integer | Maximum containers to return |
| after | query | no | string | Cursor for pagination |
| order | query | no | string | Sort order One of: asc, desc |

## GET /openai/v1/containers: responses

Response 200: Successful response

Content type: application/json. Schema: object
