---
title: "Cursor Integration: POST /cursor/v1/complete"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/v1/complete."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-8.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-10.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/v1/complete.

## POST /cursor/v1/complete

Anthropic complete (Cursor mount)

Cursor mount of the legacy Anthropic POST /v1/complete endpoint.

Operation ID: cursorAnthropicComplete. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v1/complete: request body

Required: yes.

Content type: application/json. Schema: AnthropicTextRequest

- model: string, required. Model identifier
- prompt: string, required. The prompt to complete
- max_tokens_to_sample: integer, required. Maximum tokens to generate
- stream: boolean
- temperature: number
- top_p: number
- top_k: integer
- stop_sequences: array of string
- fallbacks: array of string

### POST /cursor/v1/complete: responses

Response 200: Successful response

Content type: application/json. Schema: object

- type: string. Default: "completion"
- id: string
- completion: string
- stop_reason: string. One of: stop_sequence, max_tokens, None
- model: string
- usage: object
  - input_tokens: integer. Number of input tokens used
  - output_tokens: integer. Number of output tokens generated

## POST /cursor/v1/messages

Anthropic messages (Cursor mount)

Cursor mount of POST /anthropic/v1/messages. Same request/response shape and streaming behaviour.

Operation ID: cursorAnthropicMessages. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /cursor/v1/messages: request body

Required: yes.

Content type: application/json. Schema: AnthropicMessageRequest

## POST /cursor/v1/messages: request body (cont. 1)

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
