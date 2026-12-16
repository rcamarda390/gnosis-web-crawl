---
title: "GenAI Integration: POST /genai/v1beta/interactions/{interaction_id}/cancel"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: POST /genai/v1beta/interactions/{interaction_id}/cancel."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-4.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-6.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: POST /genai/v1beta/interactions/{interaction_id}/cancel.

## POST /genai/v1beta/interactions/{interaction_id}/cancel

Cancel a background interaction

Operation ID: genaiCancelInteraction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/v1beta/interactions/{interaction_id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| interaction_id | path | yes | string |  |
| provider | query | no | string |  |

### POST /genai/v1beta/interactions/{interaction_id}/cancel: responses

Response 200: The cancelled Interaction.

Content type: application/json. Schema: object

## GET /genai/v1beta/models

List models (Gemini format)

Lists available models in Google Gemini API format.

Operation ID: geminiListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| pageSize | query | no | integer | Maximum number of models to return |
| pageToken | query | no | string | Page token for pagination |

### GET /genai/v1beta/models: responses

Response 200: Successful response

Content type: application/json. Schema: GeminiListModelsResponse

- models: array of object
  - name: string. Model resource name (e.g., models/gemini-pro)
  - baseModelId: string
  - version: string
  - displayName: string
  - description: string
  - inputTokenLimit: integer
  - outputTokenLimit: integer
  - supportedGenerationMethods: array of string
  - thinking: boolean. Whether the model supports thinking mode
  - temperature: number. Default temperature for the model
  - maxTemperature: number. Maximum allowed temperature for the model
  - topP: number. Default nucleus-sampling value
  - topK: integer. Default top-k sampling value
- nextPageToken: string

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## GET /genai/v1beta/models/{model}/operations/{operation_id}

Retrieve video generation operation (Gemini format)

Polls the status of a long-running video generation operation produced
by models/{model}:generateVideos. The Gemini SDK appends the
operation name as a wildcard path segment. If the operation name
contains /, it must be percent-encoded in the request path (for
example, %2F) to remain conformant with OpenAPI 3.x path-parameter
semantics.

Operation ID: geminiRetrieveVideoOperation. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/models/{model}/operations/{operation_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Video model identifier (e.g. veo-3.1-generate-preview). |
| operation_id | path | yes | string | Operation name. If it contains /, it must be percent-encoded in the request path (for example, %2F). |

### GET /genai/v1beta/models/{model}/operations/{operation_id}: responses

Response 200: Operation status payload (Gemini video generation response).

Content type: application/json. Schema: object

Response 404: Operation not found. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## POST /genai/v1beta/models/{model}:countTokens

Count tokens (Gemini format)

Counts tokens using Google Gemini API format.

Operation ID: geminiCountTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /genai/v1beta/models/{model}:countTokens: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name with action (e.g., gemini-pro:countTokens) |

## POST /genai/v1beta/models/{model}:countTokens: request body

Required: yes.

Content type: application/json. Schema: object
