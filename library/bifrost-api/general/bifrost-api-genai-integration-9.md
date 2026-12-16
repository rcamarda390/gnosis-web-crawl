---
title: "GenAI Integration: POST /genai/v1beta/models/{model}:embedContent: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: POST /genai/v1beta/models/{model}:embedContent: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-8.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-10.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: POST /genai/v1beta/models/{model}:embedContent: request body (cont. 1).

## POST /genai/v1beta/models/{model}:embedContent: request body (cont. 1)

- model: string
- content: GeminiContent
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
      - code: string. The code to be executed
    - codeExecutionResult: object

## POST /genai/v1beta/models/{model}:embedContent: request body (cont. 2)

      - outcome: string. Outcome of the code execution. One of: OUTCOME_UNSPECIFIED, OUTCOME_OK, OUTCOME_FAILED, OUTCOME_DEADLINE_EXCEEDED
      - output: string. Contains stdout when successful, stderr or other description otherwise
    - videoMetadata: object
      - fps: number. Frame rate of the video. Range is (0.0, 24.0]
      - startOffset: string. Start offset of the video
      - endOffset: string. End offset of the video
    - mediaResolution: object. Per-part media resolution, overriding generationConfig.mediaResolution for this part alone. Supported on Gemini 3 and later; MEDIA_RESOLUTION_ULTRA_HIGH is image-only.
      - level: string. The tokenization quality used for the given media. One of: MEDIA_RESOLUTION_UNSPECIFIED, MEDIA_RESOLUTION_LOW, MEDIA_RESOLUTION_MEDIUM, MEDIA_RESOLUTION_HIGH, MEDIA_RESOLUTION_ULTRA_HIGH
      - numTokens: integer (int32). Required sequence length for media tokenization (Gemini API only)
- taskType: string
- title: string
- outputDimensionality: integer

## POST /genai/v1beta/models/{model}:embedContent: responses

Response 200: Successful response

Content type: application/json. Schema: GeminiEmbeddingResponse

- embeddings: array of object
  - values: array of number
  - statistics: object
    - tokenCount: integer
- metadata: object
  - billableCharacterCount: integer

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## POST /genai/v1beta/models/{model}:generateContent

Generate content (Gemini format)

Generates content using Google Gemini API format.
The model is specified in the URL path.

Operation ID: geminiGenerateContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /genai/v1beta/models/{model}:generateContent: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name with action (e.g., gemini-pro:generateContent) |

## POST /genai/v1beta/models/{model}:generateContent: request body

Required: yes.

Content type: application/json. Schema: GeminiGenerationRequest
