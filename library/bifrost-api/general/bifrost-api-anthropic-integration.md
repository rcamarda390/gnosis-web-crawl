---
title: "Anthropic Integration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-2.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration.

Anthropic-compatible API endpoints (/anthropic/*)

Operations: 14.

## POST /anthropic/v1/complete

Create completion (Anthropic legacy format)

Creates a text completion using Anthropic's legacy Complete API.
Supports streaming via SSE.

Operation ID: anthropicCreateComplete. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /anthropic/v1/complete: request body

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

### POST /anthropic/v1/complete: responses

Response 200: Successful response

Content type: application/json, text/event-stream. Schema: object

- type: string. Default: "completion"
- id: string
- completion: string
- stop_reason: string. One of: stop_sequence, max_tokens, None
- model: string
- usage: object
  - input_tokens: integer. Number of input tokens used
  - output_tokens: integer. Number of output tokens generated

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

## GET /anthropic/v1/files

List files (Anthropic format)

Lists uploaded files.

Operation ID: anthropicListFiles. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/files: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Provider to use (defaults to anthropic) |
| limit | query | no | integer | Maximum files to return Default: 30 |
| after_id | query | no | string | Cursor for pagination |

### GET /anthropic/v1/files: responses

Response 200: Successful response

Content type: application/json. Schema: object

- data: array of object
  - id: string
  - type: string. Default: "file"
  - filename: string
  - mime_type: string. MIME type of the file
  - size_bytes: integer. Size of the file in bytes
  - created_at: string (date-time)
  - downloadable: boolean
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
