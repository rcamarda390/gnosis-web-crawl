---
title: "PydanticAI Integration: POST /pydanticai/cohere/v1/tokenize"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/cohere/v1/tokenize."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-4.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-6.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/cohere/v1/tokenize.

## POST /pydanticai/cohere/v1/tokenize

Tokenize text (PydanticAI - Cohere format)

Tokenizes text using Cohere v1 API format via PydanticAI.

Operation ID: pydanticaiCohereTokenize. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /pydanticai/cohere/v1/tokenize: request body

Required: yes.

Content type: application/json. Schema: CohereCountTokensRequest

- model: string, required. Model whose tokenizer should be used
- text: string, required. Text to tokenize (1-65536 characters)

### POST /pydanticai/cohere/v1/tokenize: responses

Response 200: Successful response

Content type: application/json. Schema: CohereCountTokensResponse

- tokens: array of integer. Token IDs
- token_strings: array of string. Token strings
- meta: object. Metadata returned by the tokenize endpoint
  - api_version: object. API version metadata
    - version: string. API version

Response 400: Bad request. Schema: CohereError

Response 500: Internal server error. Schema: CohereError

## POST /pydanticai/cohere/v2/chat

Chat with model (PydanticAI - Cohere format)

Sends a chat request using Cohere-compatible format via PydanticAI.

Operation ID: pydanticaiCohereChat. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /pydanticai/cohere/v2/chat: request body

Required: yes.

Content type: application/json. Schema: CohereChatRequest

- model: string, required. Model to use for chat completion
- messages: array of CohereMessage, required. Array of message objects
  - role: string, required. One of: system, user, assistant, tool
  - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - variant 2: array of object
      - type: string, required. One of: text, image_url, thinking, document
      - text: string
      - image_url: object
      - thinking: string
      - document: object
  - tool_calls: array of object
    - id: string
    - type: string. One of: function
    - function: object
      - name: string
      - arguments: string
  - tool_call_id: string
  - tool_plan: string. Chain-of-thought style reflection (assistant only)
- tools: array of object
  - type: string. One of: function
  - function: object
    - name: string
    - description: string
    - parameters: object
- tool_choice: string. Tool choice mode - AUTO lets the model decide, NONE disables tools, REQUIRED forces tool use. One of: AUTO, NONE, REQUIRED
- temperature: number
- p: number. Top-p sampling
- k: integer. Top-k sampling
- max_tokens: integer
- stop_sequences: array of string
- frequency_penalty: number
- presence_penalty: number
- stream: boolean
- safety_mode: string. One of: CONTEXTUAL, STRICT, NONE
- log_probs: boolean
- strict_tool_choice: boolean
- thinking: object
  - type: string. One of: enabled, disabled
  - token_budget: integer
- response_format: object
  - type: string. Response format type. One of: text, json_object
  - schema: object. JSON schema for structured output (used with json_object type)
