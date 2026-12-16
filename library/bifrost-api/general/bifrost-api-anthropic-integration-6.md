---
title: "Anthropic Integration: GET /anthropic/v1/messages/batches/{batch_id}/results"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: GET /anthropic/v1/messages/batches/{batch_id}/results."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-5.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-7.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: GET /anthropic/v1/messages/batches/{batch_id}/results.

## GET /anthropic/v1/messages/batches/{batch_id}/results

Get batch results (Anthropic format)

Retrieves results of a completed batch job.

Operation ID: anthropicGetBatchResults. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/messages/batches/{batch_id}/results: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch job ID |
| x-model-provider | header | no | string | Provider for the batch |

### GET /anthropic/v1/messages/batches/{batch_id}/results: responses

Response 200: Successful response (JSONL stream)

Content type: application/x-ndjson. Schema: string

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## POST /anthropic/v1/messages/count_tokens

Count tokens (Anthropic format)

Counts the number of tokens in a message request.

Operation ID: anthropicCountTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /anthropic/v1/messages/count_tokens: request body

Required: yes.

Content type: application/json. Schema: AnthropicMessageRequest

## POST /anthropic/v1/messages/count_tokens: request body (cont. 1)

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
