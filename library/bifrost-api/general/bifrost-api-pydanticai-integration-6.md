---
title: "PydanticAI Integration: POST /pydanticai/cohere/v2/chat: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/cohere/v2/chat: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-5.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-7.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/cohere/v2/chat: responses.

## POST /pydanticai/cohere/v2/chat: responses

Response 200: Successful response

Content type: application/json. Schema: CohereChatResponse

- id: string
- finish_reason: string. One of: COMPLETE, STOP_SEQUENCE, MAX_TOKENS, TOOL_CALL, ERROR, TIMEOUT
- message: object
  - role: string
  - content: array of object
    - type: string, required. One of: text, image_url, thinking, document
    - text: string
    - image_url: object
      - url: string
    - thinking: string
    - document: object
      - data: object
      - id: string
  - tool_calls: array of object
    - id: string
    - type: string. One of: function
    - function: object
      - name: string
      - arguments: string
  - tool_plan: string
- usage: object
  - billed_units: object
    - input_tokens: integer. Number of billed input tokens
    - output_tokens: integer. Number of billed output tokens
    - search_units: integer. Number of billed search units
    - classifications: integer. Number of billed classification units
  - tokens: object
    - input_tokens: integer. Number of input tokens used
    - output_tokens: integer. Number of output tokens produced
  - cached_tokens: integer. Cached tokens
- logprobs: array of object. Log probabilities (if requested)
  - token_ids: array of integer. Token IDs of each token in text chunk
  - text: string. Text chunk for log probabilities
  - logprobs: array of number. Log probability of each token
Content type: text/event-stream. Schema: object

## POST /pydanticai/cohere/v2/chat: responses (cont. 1)

- type: string. Type of streaming event. One of: message-start, content-start, content-delta, content-end, tool-plan-delta, tool-call-start, tool-call-delta, tool-call-end, citation-start, citation-end, message-end, debug
- id: string. Event ID (for message-start)
- index: integer. Index for indexed events
- delta: object
  - message: object
    - role: string. Message role (for message-start)
    - content: one of: object, array of object. Content for content events
    - tool_plan: string. Tool plan content (for tool-plan-delta)
    - tool_calls: one of: object, array of object. Tool calls (for tool-call events)
    - citations: one of: object, array of object. Citations (for citation events)
  - finish_reason: string. One of: COMPLETE, STOP_SEQUENCE, MAX_TOKENS, TOOL_CALL, ERROR, TIMEOUT
  - usage: object
    - billed_units: object
      - input_tokens: integer. Number of billed input tokens
      - output_tokens: integer. Number of billed output tokens
      - search_units: integer. Number of billed search units
      - classifications: integer. Number of billed classification units
    - tokens: object
      - input_tokens: integer. Number of input tokens used
      - output_tokens: integer. Number of output tokens produced
    - cached_tokens: integer. Cached tokens

Response 400: Bad request. Schema: CohereError

Response 500: Internal server error. Schema: CohereError

## POST /pydanticai/cohere/v2/embed

Create embeddings (PydanticAI - Cohere format)

Creates embeddings using Cohere-compatible format via PydanticAI.

Operation ID: pydanticaiCohereEmbed. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.
