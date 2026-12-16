---
title: "PydanticAI Integration: GET /pydanticai/genai/v1beta/models"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: GET /pydanticai/genai/v1beta/models."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-7.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-9.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: GET /pydanticai/genai/v1beta/models.

## GET /pydanticai/genai/v1beta/models

List models (PydanticAI - Gemini format)

Lists available models in Google Gemini API format via PydanticAI.

Operation ID: pydanticaiGeminiListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /pydanticai/genai/v1beta/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| pageSize | query | no | integer | Maximum number of models to return |
| pageToken | query | no | string | Page token for pagination |

### GET /pydanticai/genai/v1beta/models: responses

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

## POST /pydanticai/genai/v1beta/models/{model}:generateContent

Generate content (PydanticAI - Gemini format)

Generates content using Google Gemini-compatible format via PydanticAI.

Operation ID: pydanticaiGeminiGenerateContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name with action |

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body

Required: yes.

Content type: application/json. Schema: GeminiGenerationRequest

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 1)

- model: string. Model field for explicit model specification
- contents: array of GeminiContent. Content for the model to process
  - role: string. The producer of the content. Must be either 'user' or 'model'. One of: user, model
  - parts: array of GeminiPart. List of parts that constitute a single message
    - text: string. Text part (can be code)
    - thought: boolean. Indicates if the part is thought from the model
    - thoughtSignature: string (byte). Opaque signature for thought that can be reused in subsequent requests
    - inlineData: object
      - mimeType: string. The IANA standard MIME type of the source data
      - data: string (byte). Base64-encoded raw bytes
      - displayName: string. Display name of the blob (not currently used in GenerateContent calls)
    - fileData: object
      - mimeType: string. The IANA standard MIME type of the source data
      - fileUri: string. URI of the file
      - displayName: string. Display name of the file data
    - functionCall: object
      - id: string. Unique ID of the function call. If populated, client should return response with matching id
      - name: string. The name of the function to call. Matches FunctionDeclaration.name
      - args: object. Function parameters and values in JSON object format
    - functionResponse: object
      - id: string. ID of the function call this response is for. Matches FunctionCall.id
      - name: string. The name of the function. Matches FunctionDeclaration.name and FunctionCall.name
      - response: object. Function response in JSON object format. Use "output" key for output and "error" key for error details
      - willContinue: boolean. Signals that function call continues (NON_BLOCKING only). If false, future responses will not be considered
      - scheduling: string. How the response should be scheduled (NON_BLOCKING only). Defaults to WHEN_IDLE
    - executableCode: object
      - language: string. Programming language of the code
