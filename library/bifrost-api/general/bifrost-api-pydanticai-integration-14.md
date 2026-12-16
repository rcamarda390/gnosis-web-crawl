---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-13.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-15.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 3).

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 3)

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

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 4)

    - thinkingBudget: integer. Thinking budget in tokens
    - thinkingLevel: string. Thinking level preset. One of: THINKING_LEVEL_UNSPECIFIED, LOW, HIGH
  - frequencyPenalty: number. Frequency penalty for token generation
  - presencePenalty: number. Presence penalty for token generation
  - seed: integer. Seed for deterministic generation
  - logprobs: integer. Number of log probabilities to return
  - responseLogprobs: boolean. If true, export logprobs results in response
  - audioTimestamp: boolean. If enabled, audio timestamp will be included in request
  - mediaResolution: string. Media resolution specification
  - routingConfig: object
    - autoMode: object
      - modelRoutingPreference: string. Model routing preference
    - manualMode: object
      - modelName: string. Model name to use
  - modelSelectionConfig: object
    - featureSelectionPreference: string. Options for feature selection preference
  - enableAffectiveDialog: boolean. If enabled, model will detect emotions and adapt responses
- safetySettings: array of object
  - category: string. Harm category
  - threshold: string. The harm block threshold
  - method: string. Determines if harm block uses probability or probability and severity scores
- tools: array of object
  - functionDeclarations: array of object
    - name: string. Function name. Must start with letter/underscore, a-z, A-Z, 0-9, underscores, dots, dashes. Max 64 chars
    - description: string. Description and purpose of the function
    - parameters: GeminiSchema. Schema object for defining input/output data types (OpenAPI 3.0 subset)
      - (fields of GeminiSchema listed above)
    - parametersJsonSchema: object. Alternative to parameters using JSON Schema format
    - response: GeminiSchema. Schema object for defining input/output data types (OpenAPI 3.0 subset)
      - (fields of GeminiSchema listed above)
    - responseJsonSchema: object. Alternative to response using JSON Schema format
