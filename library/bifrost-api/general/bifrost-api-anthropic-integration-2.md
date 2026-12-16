---
title: "Anthropic Integration: POST /anthropic/v1/files"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: POST /anthropic/v1/files."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-3.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: POST /anthropic/v1/files.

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
