---
title: "Anthropic Integration: GET /anthropic/v1/files/{file_id}/content"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: GET /anthropic/v1/files/{file_id}/content."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-4.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: GET /anthropic/v1/files/{file_id}/content.

## GET /anthropic/v1/files/{file_id}/content

Get file content (Anthropic format)

Retrieves file content. Returns raw binary file data when Accept header is set to application/octet-stream,
or file metadata as JSON when Accept header is set to application/json.

Operation ID: anthropicGetFileContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/files/{file_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | File ID |
| x-model-provider | header | no | string | Provider for the file |
| Accept | header | no | string | Response content type - use application/octet-stream for binary download One of: application/json, application/octet-stream Default: "application/json" |

### GET /anthropic/v1/files/{file_id}/content: responses

Response 200: Successful response. Returns file metadata as JSON or raw binary file content. When returning binary content, the Content-Type header indicates the file's MIME type and Content-Disposition header may include the filename.. Headers: Content-Disposition, Content-Type

Content type: application/json. Schema: object

- id: string
- type: string. Default: "file"
- filename: string
- mime_type: string. MIME type of the file
- size_bytes: integer. Size of the file in bytes
- created_at: string (date-time)
- downloadable: boolean
Content type: application/octet-stream. Schema: string (binary)
Raw binary file content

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

## POST /anthropic/v1/messages

Create message (Anthropic format)

Creates a message using Anthropic Messages API format.
Supports streaming via SSE.

Async inference: Send x-bf-async: true to submit the request as a background job and receive a job ID immediately. Poll with x-bf-async-id: <job-id> to retrieve the result. When the job is still processing, the response will have an empty content array. When completed, content will contain the full result. See [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) for details.

Operation ID: anthropicCreateMessage. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /anthropic/v1/messages: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async | header | no | string | Set to true to submit this request as an async job. Returns immediately with a job ID. Not compatible with streaming. One of: true |
| x-bf-async-id | header | no | string | Poll for results of a previously submitted async job by providing the job ID returned from the initial async request. |
| x-bf-async-job-result-ttl | header | no | integer | Override the default result TTL in seconds. Results expire after this duration from completion time. Default: 3600 |

## POST /anthropic/v1/messages: request body

Required: yes.

Content type: application/json. Schema: AnthropicMessageRequest
