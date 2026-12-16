---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-8.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-10.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 2).

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 2)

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

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 3)

    - description: string. The description of the data
    - nullable: boolean. Indicates if the value may be null
    - enum: array of string. Possible values for primitive types with enum format
    - properties: object, map of string to GeminiSchema. Properties of Type.OBJECT
      - (recursive: GeminiSchema)
    - required: array of string. Required properties of Type.OBJECT
    - items: GeminiSchema. Schema object for defining input/output data types (OpenAPI 3.0 subset)
      - (recursive: GeminiSchema)
    - minItems: integer. Minimum number of elements for Type.ARRAY
    - maxItems: integer. Maximum number of elements for Type.ARRAY
    - minLength: integer. Minimum length of Type.STRING
    - maxLength: integer. Maximum length of Type.STRING
    - minimum: number. Minimum value of Type.INTEGER and Type.NUMBER
    - maximum: number. Maximum value of Type.INTEGER and Type.NUMBER
    - pattern: string. Pattern to restrict a string to a regular expression
    - default: any. Default value of the data
    - example: any. Example of the object (only populated when object is root)
    - anyOf: array of GeminiSchema. Value should be validated against any of the subschemas
      - (recursive: GeminiSchema)
    - propertyOrdering: array of string. Order of the properties (not standard OpenAPI)
    - minProperties: integer. Minimum number of properties for Type.OBJECT
    - maxProperties: integer. Maximum number of properties for Type.OBJECT
  - responseJsonSchema: object. Alternative to responseSchema using JSON Schema format
  - responseModalities: array of string. The modalities of the response
  - speechConfig: object
    - voiceConfig: object
      - prebuiltVoiceConfig: object
    - multiSpeakerVoiceConfig: object
      - speakerVoiceConfigs: array of object
    - languageCode: string. Language code (ISO 639) for speech synthesis. Only available for Live API
  - thinkingConfig: object
    - includeThoughts: boolean. Whether to include thoughts in the response
