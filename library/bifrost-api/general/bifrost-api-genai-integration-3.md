---
title: "GenAI Integration: PATCH /genai/v1beta/cachedContents/{cached_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: PATCH /genai/v1beta/cachedContents/{cached_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-4.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: PATCH /genai/v1beta/cachedContents/{cached_id}.

## PATCH /genai/v1beta/cachedContents/{cached_id}

Update cached content (Gemini format)

Updates the TTL or expiration time of a cached content entry. Only
ttl or expireTime may be modified.

Operation ID: geminiUpdateCachedContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### PATCH /genai/v1beta/cachedContents/{cached_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| cached_id | path | yes | string |  |
| x-model-provider | header | no | string |  |

### PATCH /genai/v1beta/cachedContents/{cached_id}: request body

Required: yes.

Content type: application/json. Schema: object

- ttl: string. TTL in protobuf duration format.
- expireTime: string (date-time)

### PATCH /genai/v1beta/cachedContents/{cached_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: GeminiError

## DELETE /genai/v1beta/cachedContents/{cached_id}

Delete cached content (Gemini format)

Operation ID: geminiDeleteCachedContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /genai/v1beta/cachedContents/{cached_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| cached_id | path | yes | string |  |
| x-model-provider | header | no | string |  |

### DELETE /genai/v1beta/cachedContents/{cached_id}: responses

Response 200: Deletion accepted. Returns an empty JSON object ({}), mirroring Gemini's native delete response.

Content type: application/json. Schema: object

Response 404: Cached content not found. Schema: GeminiError

## GET /genai/v1beta/files

List files (Gemini format)

Lists uploaded files in Google Gemini API format.

Operation ID: geminiListFiles. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/files: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| pageSize | query | no | integer | Maximum number of files to return |
| pageToken | query | no | string | Page token for pagination |

### GET /genai/v1beta/files: responses

Response 200: Successful response

Content type: application/json. Schema: object

- files: array of object
  - name: string. File resource name (e.g., files/abc123)
  - displayName: string
  - mimeType: string
  - sizeBytes: string. Size in bytes (returned as string by Gemini API)
  - createTime: string (date-time)
  - updateTime: string (date-time)
  - expirationTime: string (date-time)
  - sha256Hash: string
  - uri: string. URI for accessing the file content
  - state: string. One of: STATE_UNSPECIFIED, PROCESSING, ACTIVE, FAILED
  - error: object
    - code: integer
    - message: string
  - videoMetadata: object
    - videoDuration: string
- nextPageToken: string

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/files/{file_id}

Retrieve file (Gemini format)

Retrieves file metadata in Google Gemini API format.

Note: This endpoint returns file metadata only. Direct file content
download is not supported by Gemini Files API. Use the file.uri
field from the response to access the file content.

Operation ID: geminiRetrieveFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | File ID |

### GET /genai/v1beta/files/{file_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

- name: string. File resource name (e.g., files/abc123)
- displayName: string
- mimeType: string
- sizeBytes: string. Size in bytes (returned as string by Gemini API)
- createTime: string (date-time)
- updateTime: string (date-time)
- expirationTime: string (date-time)
- sha256Hash: string
- uri: string. URI for accessing the file content
- state: string. One of: STATE_UNSPECIFIED, PROCESSING, ACTIVE, FAILED
- error: object
  - code: integer
  - message: string
- videoMetadata: object
  - videoDuration: string

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError
