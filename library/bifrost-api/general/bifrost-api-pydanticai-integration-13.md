---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-12.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-14.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 1).

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 1)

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

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 2)

      - code: string. The code to be executed
    - codeExecutionResult: object
      - outcome: string. Outcome of the code execution. One of: OUTCOME_UNSPECIFIED, OUTCOME_OK, OUTCOME_FAILED, OUTCOME_DEADLINE_EXCEEDED
      - output: string. Contains stdout when successful, stderr or other description otherwise
    - videoMetadata: object
      - fps: number. Frame rate of the video. Range is (0.0, 24.0]
      - startOffset: string. Start offset of the video
      - endOffset: string. End offset of the video
    - mediaResolution: object. Per-part media resolution, overriding generationConfig.mediaResolution for this part alone. Supported on Gemini 3 and later; MEDIA_RESOLUTION_ULTRA_HIGH is image-only.
      - level: string. The tokenization quality used for the given media. One of: MEDIA_RESOLUTION_UNSPECIFIED, MEDIA_RESOLUTION_LOW, MEDIA_RESOLUTION_MEDIUM, MEDIA_RESOLUTION_HIGH, MEDIA_RESOLUTION_ULTRA_HIGH
      - numTokens: integer (int32). Required sequence length for media tokenization (Gemini API only)
- systemInstruction: GeminiContent. System instruction for the model
  - (fields of GeminiContent listed above)
- generationConfig: object
  - temperature: number. Controls the randomness of predictions
  - topP: number. Nucleus sampling parameter
  - topK: integer. Top-k sampling parameter
  - candidateCount: integer. Number of candidates to generate. Defaults to 1
  - maxOutputTokens: integer. Maximum number of output tokens to generate per message
  - stopSequences: array of string. Stop sequences
  - responseMimeType: string. Output response mimetype (text/plain, application/json)
  - responseSchema: GeminiSchema. Schema object for defining input/output data types (OpenAPI 3.0 subset)
    - type: string. The type of the data. One of: TYPE_UNSPECIFIED, STRING, NUMBER, INTEGER, BOOLEAN, ARRAY, OBJECT, NULL
    - format: string. Format of the data (e.g., float, double, int32, int64, email, byte)
    - title: string. The title of the Schema
