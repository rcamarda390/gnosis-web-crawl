---
title: "LangChain Integration: POST /langchain/anthropic/v1/messages/count_tokens: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use LangChain Integration: POST /langchain/anthropic/v1/messages/count_tokens: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-4.md
---

# LangChain Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LangChain Integration: POST /langchain/anthropic/v1/messages/count_tokens: request body (cont. 1).

## POST /langchain/anthropic/v1/messages/count_tokens: request body (cont. 1)

- model: string, required. Model identifier (e.g., claude-3-opus-20240229)
- max_tokens: integer, required. Maximum tokens to generate
- messages: array of AnthropicMessage, required. List of messages in the conversation
  - role: string, required. One of: user, assistant
  - content: one of: string, array of AnthropicContentBlock, required. Content - can be a string or array of content blocks
    - variant 2: array of AnthropicContentBlock
      - type: string, required. One of: text, image, document, tool_use, server_tool_use, tool_result, web_search_result, mcp_tool_use, mcp_tool_result, thinking, redacted_thinking
      - text: string. For text content
      - thinking: string. For thinking content
      - signature: string. For signature content
      - data: string. For data content (encrypted data for redacted thinking)
      - tool_use_id: string. For tool_result content
      - id: string. For tool_use content
      - name: string. For tool_use content
      - input: object. For tool_use content
      - server_name: string. For mcp_tool_use content
      - content: one of: string, array of AnthropicContentBlock. For tool_result content
      - source: object. For image/document content
      - cache_control: CacheControl. Cache control settings for content blocks
      - citations: object. For document content
      - context: string. For document content
      - title: string. For document content
- system: one of: string, array of AnthropicContentBlock. System prompt
  - variant 2: array of AnthropicContentBlock
    - (fields of AnthropicContentBlock listed above)
- cache_control: CacheControl. Cache control settings for content blocks
  - type: string. One of: ephemeral
  - ttl: string. Time to live (e.g., "1m", "1h")
- metadata: object
  - user_id: string
- stream: boolean. Whether to stream the response
- temperature: number
- top_p: number
- top_k: integer
- stop_sequences: array of string
- tools: array of object

## POST /langchain/anthropic/v1/messages/count_tokens: request body (cont. 2)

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

## POST /langchain/anthropic/v1/messages/count_tokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- input_tokens: integer. Number of input tokens

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object
