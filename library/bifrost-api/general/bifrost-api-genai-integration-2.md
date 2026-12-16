---
title: "GenAI Integration: POST /genai/v1beta/batches/{batch_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: POST /genai/v1beta/batches/{batch_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-3.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: POST /genai/v1beta/batches/{batch_id}.

## POST /genai/v1beta/batches/{batch_id}

Cancel a batch job (Gemini format)

Cancels a batch job. Gemini conventionally sends the request as
/v1beta/batches/{batch_id}:cancel; the router matches the :cancel
suffix into the batch_id path parameter.

Operation ID: geminiCancelBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/v1beta/batches/{batch_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string | Batch identifier, optionally with a :cancel action suffix. |

### POST /genai/v1beta/batches/{batch_id}: responses

Response 200: Cancellation accepted.

Content type: application/json. Schema: object

Response 404: Batch not found. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## DELETE /genai/v1beta/batches/{batch_id}

Delete a batch job (Gemini format)

Operation ID: geminiDeleteBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /genai/v1beta/batches/{batch_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| batch_id | path | yes | string |  |

### DELETE /genai/v1beta/batches/{batch_id}: responses

Response 200: Successful response (empty object on Gemini).

Content type: application/json. Schema: object

Response 404: Batch not found. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/cachedContents

List cached content entries (Gemini format)

Operation ID: geminiListCachedContents. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/cachedContents: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| pageSize | query | no | integer |  |
| pageToken | query | no | string |  |
| x-model-provider | header | no | string |  |

### GET /genai/v1beta/cachedContents: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 500: Internal server error. Schema: GeminiError

## POST /genai/v1beta/cachedContents

Create cached content (Gemini format)

Creates a cached content entry that can be re-used across subsequent
generate-content calls to reduce repeated prefix tokens.

Operation ID: geminiCreateCachedContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/v1beta/cachedContents: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Optional provider override. Defaults to gemini. Use vertex to route to Vertex. |

### POST /genai/v1beta/cachedContents: request body

Required: yes.

Content type: application/json. Schema: object

- model: string, required. Gemini model identifier (e.g. gemini-1.5-pro). The models/ prefix is stripped.
- displayName: string
- systemInstruction: object. System instruction content.
- contents: array of any
- tools: array of any
- toolConfig: any
- ttl: string. TTL in protobuf duration format (e.g. 3600s).
- expireTime: string (date-time)

### POST /genai/v1beta/cachedContents: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/cachedContents/{cached_id}

Retrieve cached content (Gemini format)

Operation ID: geminiRetrieveCachedContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/cachedContents/{cached_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| cached_id | path | yes | string |  |
| x-model-provider | header | no | string |  |

### GET /genai/v1beta/cachedContents/{cached_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 404: Cached content not found. Schema: GeminiError
