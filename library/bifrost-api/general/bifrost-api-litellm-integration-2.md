---
title: "LiteLLM Integration: POST /litellm/anthropic/v1/messages: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#litellm-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use LiteLLM Integration: POST /litellm/anthropic/v1/messages: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-litellm-integration.md
  - by-subject/bifrost-api/general/bifrost-api-litellm-integration-3.md
---

# LiteLLM Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#litellm-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LiteLLM Integration: POST /litellm/anthropic/v1/messages: request body (cont. 2).

## POST /litellm/anthropic/v1/messages: request body (cont. 2)

  - type: string. One of: custom, bash_20250124, computer_20250124, computer_20251124, code_execution_20250522, code_execution_20250825, code_execution_20260120, text_editor_20250124, text_editor_20250429, text_editor_20250728, web_search_20250305, web_search_20260209, web_fetch_20250910, web_fetch_20260209, web_fetch_20260309, memory_20250818, tool_search_tool_bm25, tool_search_tool_bm25_20251119, tool_search_tool_regex, tool_search_tool_regex_20251119
  - name: string. Tool name (for custom tools)
  - description: string
  - input_schema: object. JSON Schema for tool input
  - cache_control: CacheControl. Cache control settings for content blocks
    - (fields of CacheControl listed above)
  - display_width_px: integer
  - display_height_px: integer
  - display_number: integer
  - enable_zoom: boolean
  - max_uses: integer
  - allowed_domains: array of string
  - blocked_domains: array of string
  - user_location: object
    - type: string. One of: approximate
    - city: string
    - country: string
    - timezone: string
- tool_choice: one of: object
  - variant 1: object
    - type: string. One of: auto, any, tool, none
    - name: string. Required when type is 'tool'
    - disable_parallel_tool_use: boolean
- mcp_servers: array of object. MCP servers configuration (requires beta header)
  - type: string
  - name: string
  - url: string
  - authorization_token: string. Authorization token for the MCP server
  - tool_configuration: object
    - enabled: boolean
    - allowed_tools: array of string
- thinking: object
  - type: string. One of: enabled, disabled
  - budget_tokens: integer
- output_format: object. Structured output format (requires beta header)
- fallbacks: array of string

## POST /litellm/anthropic/v1/messages: responses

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

## POST /litellm/bedrock/model/{modelId}/converse

Converse with model (LiteLLM - Bedrock format)

Sends messages using AWS Bedrock Converse-compatible format via LiteLLM.

Operation ID: litellmBedrockConverse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /litellm/bedrock/model/{modelId}/converse: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Model ID |

## POST /litellm/bedrock/model/{modelId}/converse: request body

Required: yes.

Content type: application/json. Schema: BedrockConverseRequest
