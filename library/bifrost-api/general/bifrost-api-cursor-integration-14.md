---
title: "Cursor Integration: GET /cursor/v1beta/models"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: GET /cursor/v1beta/models."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-13.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-15.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: GET /cursor/v1beta/models.

## GET /cursor/v1beta/models

Gemini list models (Cursor mount)

Cursor mount of GET /genai/v1beta/models.

Operation ID: cursorGeminiListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /cursor/v1beta/models: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v1beta/models/{model}

Gemini model action (Cursor mount)

Cursor mount of Gemini's wildcard generate-content/embed/count-tokens/
predict endpoints. The model path parameter includes the action
suffix (e.g. gemini-pro:generateContent).

Operation ID: cursorGeminiModelAction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /cursor/v1beta/models/{model}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name optionally followed by an action suffix. |

## POST /cursor/v1beta/models/{model}: request body

Required: yes.

Content type: application/json. Schema: GeminiGenerationRequest

## POST /cursor/v1beta/models/{model}: request body (cont. 1)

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
