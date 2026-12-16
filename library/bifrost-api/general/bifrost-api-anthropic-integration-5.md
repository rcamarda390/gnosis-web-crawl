---
title: "Anthropic Integration: POST /anthropic/v1/messages: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-4.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-6.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages: responses.

## POST /anthropic/v1/messages: responses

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

Response 400: Bad request

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

Response 500: Internal server error

Content type: application/json. Schema: object

## POST /anthropic/v1/messages: responses (cont. 1)

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

## GET /anthropic/v1/messages/batches

List batch jobs (Anthropic format)

Lists batch processing jobs.

Operation ID: anthropicListBatches. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/messages/batches: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Provider to use (defaults to anthropic) |
| page_size | query | no | integer | Maximum number of batches to return Default: 20 |
| page_token | query | no | string | Cursor for pagination |

### GET /anthropic/v1/messages/batches: responses

Response 200: Successful response

Content type: application/json. Schema: object

- data: array of object
  - id: string
  - type: string. Default: "message_batch"
  - processing_status: string. One of: in_progress, ended, canceling
  - request_counts: object
    - processing: integer
    - succeeded: integer
    - errored: integer
    - canceled: integer
    - expired: integer
  - ended_at: string (date-time), nullable
  - created_at: string (date-time)
  - expires_at: string (date-time)
  - archived_at: string (date-time), nullable
  - cancel_initiated_at: string (date-time), nullable
  - results_url: string, nullable
- has_more: boolean
- first_id: string
- last_id: string

Response 400: Bad request

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

Response 500: Internal server error

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message
