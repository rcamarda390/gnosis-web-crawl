---
title: "GenAI Integration: POST /genai/v1beta/models/{model}:countTokens: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: POST /genai/v1beta/models/{model}:countTokens: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-7.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-9.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: POST /genai/v1beta/models/{model}:countTokens: request body (cont. 5).

## POST /genai/v1beta/models/{model}:countTokens: request body (cont. 5)

      - responseJsonSchema: object. Alternative to response using JSON Schema format
      - behavior: string. Function behavior mode. BLOCKING waits for response, NON_BLOCKING continues conversation. One of: UNSPECIFIED, BLOCKING, NON_BLOCKING
    - googleSearch: object
      - timeRangeFilter: object
      - excludeDomains: array of string. List of domains to exclude from search results (max 2000)
    - googleSearchRetrieval: object
      - dynamicRetrievalConfig: object
    - retrieval: object
      - disableAttribution: boolean. Deprecated. This option is no longer supported. Deprecated
      - externalApi: object
      - vertexAiSearch: object
      - vertexRagStore: object
    - codeExecution: object. Enables code execution by the model
    - enterpriseWebSearch: object
      - excludeDomains: array of string. List of domains to exclude (max 2000)
    - googleMaps: object
      - authConfig: object
    - urlContext: object. Tool to support URL context retrieval
    - computerUse: object
      - environment: string. The environment being operated. One of: ENVIRONMENT_UNSPECIFIED, ENVIRONMENT_BROWSER
  - toolConfig: object
    - functionCallingConfig: object
      - mode: string. Function calling mode. One of: MODE_UNSPECIFIED, AUTO, ANY, NONE, VALIDATED
      - allowedFunctionNames: array of string. Function names to call when mode is ANY
    - retrievalConfig: object
      - latLng: object
      - languageCode: string
  - cachedContent: string. Cached content resource name
  - labels: object, map of string to string. Labels for the request
  - requests: array of GeminiEmbeddingRequest. Batch embedding requests
    - model: string
    - content: GeminiContent
      - (fields of GeminiContent listed above)
    - taskType: string
    - title: string
    - outputDimensionality: integer
  - fallbacks: array of string

## POST /genai/v1beta/models/{model}:countTokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- totalTokens: integer. Number of tokens that the model tokenizes the prompt into
- cachedContentTokenCount: integer. Number of tokens in the cached part of the prompt
- promptTokensDetails: array of object. Modalities processed in the request input
  - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
  - tokenCount: integer
- cacheTokensDetails: array of object. Modalities in the cached content
  - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
  - tokenCount: integer

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## POST /genai/v1beta/models/{model}:embedContent

Embed content (Gemini format)

Creates embeddings using Google Gemini API format.

Operation ID: geminiEmbedContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /genai/v1beta/models/{model}:embedContent: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name with action (e.g., embedding-001:embedContent) |

## POST /genai/v1beta/models/{model}:embedContent: request body

Required: yes.

Content type: application/json. Schema: GeminiEmbeddingRequest
