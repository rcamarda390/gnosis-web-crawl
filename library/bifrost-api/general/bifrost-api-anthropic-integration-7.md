---
title: "Anthropic Integration: POST /anthropic/v1/messages/count_tokens: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages/count_tokens: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-6.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-8.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages/count_tokens: request body (cont. 2).

## POST /anthropic/v1/messages/count_tokens: request body (cont. 2)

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

## POST /anthropic/v1/messages/count_tokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- input_tokens: integer. Number of input tokens

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## POST /anthropic/v1/messages/{path}

Create message (Anthropic format) - wildcard

Handles extended messages API paths.

Operation ID: anthropicCreateMessageWildcard. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /anthropic/v1/messages/{path}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| path | path | yes | string | Extended path |

## POST /anthropic/v1/messages/{path}: request body

Required: yes.

Content type: application/json. Schema: AnthropicMessageRequest
