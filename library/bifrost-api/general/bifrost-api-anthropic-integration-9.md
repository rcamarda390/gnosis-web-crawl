---
title: "Anthropic Integration: POST /anthropic/v1/messages/count_tokens: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/messages/count_tokens: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-8.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-10.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/messages/count_tokens: responses.

## POST /anthropic/v1/messages/count_tokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- input_tokens: integer. Number of input tokens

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

## POST /anthropic/v1/messages/{path}: request body (cont. 1)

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
