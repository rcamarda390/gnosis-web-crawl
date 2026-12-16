---
title: "Cursor Integration: POST /cursor/v1/messages/{path}: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/v1/messages/{path}: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-12.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-14.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/v1/messages/{path}: request body (cont. 2).

## POST /cursor/v1/messages/{path}: request body (cont. 2)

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

## POST /cursor/v1/messages/{path}: responses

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

## GET /cursor/v1/models

List models (Cursor)

Lists available models, returning the OpenAI /v1/models shape.

Operation ID: cursorListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /cursor/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 500: Internal server error. Schema: BifrostError

## POST /cursor/v1/rank

Vertex rank (Cursor mount)

Cursor mount of POST /genai/v1/rank — Vertex AI ranking.

Operation ID: cursorVertexRank. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v1/rank: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/v1/rank: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v1/tokenize

Cohere tokenize (Cursor mount)

Operation ID: cursorCohereTokenize. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v1/tokenize: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/v1/tokenize: responses

Response 200: Successful response

Content type: application/json. Schema: object
