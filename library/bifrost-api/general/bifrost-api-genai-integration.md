---
title: "GenAI Integration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-2.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration.

Google GenAI (Gemini) compatible API endpoints (/genai/*)

Operations: 25.

## POST /genai/upload/v1beta/files

Upload file (Gemini format)

Uploads a file using Google Gemini API format.

This is a multipart upload with two parts:
- "metadata": JSON object containing file metadata
- "file": Binary file content

Note: Direct file content download is not supported by Gemini Files API.
Use the file.uri field from the response to access uploaded files.

Operation ID: geminiUploadFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/upload/v1beta/files: request body

Required: yes.

Content type: multipart/form-data. Schema: object
Multipart upload for Gemini Files API. Send two parts: - "metadata": JSON object {"file": {"displayName": "<optional label>"}} - "file": binary content Note: Direct file content download is not supported by Gemini Files API. Use the file.uri field from the response to access the file.

- metadata: object. JSON metadata part; see encoding at the path for contentType application/json.
  - file: object
    - displayName: string
- file: string (binary), required

### POST /genai/upload/v1beta/files: responses

Response 200: Successful response

Content type: application/json. Schema: object

- file: object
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

## POST /genai/v1/rank

Rerank documents (Vertex Rank)

Reranks records using Google Vertex AI's Ranking API. The request body
follows the Vertex rankRecords schema.

Operation ID: vertexRank. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/v1/rank: request body

Required: yes.

Content type: application/json. Schema: object

- model: string. Vertex ranking model identifier.
- query: string
- records: array of object
  - id: string
  - title: string
  - content: string
- topN: integer
- ignoreRecordDetailsInResponse: boolean

### POST /genai/v1/rank: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/batches

List batch jobs (Gemini format)

Lists batch jobs in Gemini format. Supports pageSize / pageToken pagination.

Operation ID: geminiListBatches. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/batches: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| pageSize | query | no | integer |  |
| pageToken | query | no | string |  |

### GET /genai/v1beta/batches: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/batches/{batch_id}

Retrieve a batch job (Gemini format)

Operation ID: geminiRetrieveBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/batches/{batch_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string |  |

### GET /genai/v1beta/batches/{batch_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 404: Batch not found. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError
