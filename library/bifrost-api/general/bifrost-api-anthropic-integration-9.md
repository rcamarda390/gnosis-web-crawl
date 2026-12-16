---
title: "Anthropic Integration: POST /anthropic/v1/messages/{path}: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages/{path}: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-8.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages/{path}: responses.

## POST /anthropic/v1/messages/{path}: responses

Response 200: Successful response

Content type: application/json. Schema: AnthropicMessageResponse

- id: string
- type: string. Default: "message"
- role: string. Default: "assistant"
- content: array of AnthropicContentBlock
  - (fields of AnthropicContentBlock listed above)
- model: string
- stop_reason: string. One of: end_turn, max_tokens, stop_sequence, tool_use, pause_turn, refusal, model_context_window_exceeded, None
- stop_sequence: string, nullable
- usage: object
  - input_tokens: integer
  - output_tokens: integer
  - cache_creation_input_tokens: integer
  - cache_read_input_tokens: integer
  - cache_creation: object
    - ephemeral_5m_input_tokens: integer
    - ephemeral_1h_input_tokens: integer
Content type: text/event-stream. Schema: object

- id: string
- type: string. One of: message_start, content_block_start, content_block_delta, content_block_stop, message_delta, message_stop, ping, error
- message: AnthropicMessageResponse
  - (fields of AnthropicMessageResponse listed above)
- index: integer
- content_block: AnthropicContentBlock
  - (fields of AnthropicContentBlock listed above)
- delta: object
  - type: string. One of: text_delta, input_json_delta, thinking_delta, signature_delta
  - text: string
  - partial_json: string
  - thinking: string
  - signature: string
  - stop_reason: string
  - stop_sequence: string
- usage: object
  - input_tokens: integer
  - output_tokens: integer
  - cache_creation_input_tokens: integer
  - cache_read_input_tokens: integer
  - cache_creation: object
    - ephemeral_5m_input_tokens: integer
    - ephemeral_1h_input_tokens: integer
- error: object
  - type: string
  - message: string

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## GET /anthropic/v1/models

List models (Anthropic format)

Lists available models in Anthropic format.

Operation ID: anthropicListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of models to return |
| before_id | query | no | string | Return models before this ID |
| after_id | query | no | string | Return models after this ID |

### GET /anthropic/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: AnthropicListModelsResponse

- data: array of object
  - id: string. Model identifier
  - type: string. Default: "model"
  - display_name: string. Human-readable name. A catalog display_name attribute wins over the provider name.
  - description: string. Short description from the catalog description attribute or the provider. Omitted when empty.
  - created_at: string (date-time)
- has_more: boolean
- first_id: string
- last_id: string

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object
