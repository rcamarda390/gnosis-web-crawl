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

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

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

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## POST /anthropic/v1/files

Upload file (Anthropic format)

Uploads a file. Use x-model-provider header to specify the provider.

Operation ID: anthropicUploadFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /anthropic/v1/files: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Provider to use (defaults to anthropic) |

### POST /anthropic/v1/files: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- file: string (binary), required. File to upload (raw file content)
- filename: string. Original filename
- purpose: string. Purpose of the file (e.g., "batch")

### POST /anthropic/v1/files: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- type: string. Default: "file"
- filename: string
- mime_type: string. MIME type of the file
- size_bytes: integer. Size of the file in bytes
- created_at: string (date-time)
- downloadable: boolean

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object

## DELETE /anthropic/v1/files/{file_id}

Delete file (Anthropic format)

Deletes an uploaded file.

Operation ID: anthropicDeleteFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /anthropic/v1/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | File ID to delete |
| x-model-provider | header | no | string | Provider for the file |

### DELETE /anthropic/v1/files/{file_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- type: string. Default: "file_deleted"

Response 400: Bad request. Schema: object

Response 500: Internal server error. Schema: object
