---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-14.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-16.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 5).

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 5)

    - behavior: string. Function behavior mode. BLOCKING waits for response, NON_BLOCKING continues conversation. One of: UNSPECIFIED, BLOCKING, NON_BLOCKING
  - googleSearch: object
    - timeRangeFilter: object
      - startTime: string (date-time)
      - endTime: string (date-time)
    - excludeDomains: array of string. List of domains to exclude from search results (max 2000)
  - googleSearchRetrieval: object
    - dynamicRetrievalConfig: object
      - mode: string. The mode of the predictor for dynamic retrieval
      - dynamicThreshold: number. Threshold for dynamic retrieval
  - retrieval: object
    - disableAttribution: boolean. Deprecated. This option is no longer supported. Deprecated
    - externalApi: object
      - endpoint: string. The endpoint of the external API
      - apiSpec: string. One of: API_SPEC_UNSPECIFIED, SIMPLE_SEARCH, ELASTIC_SEARCH
      - authConfig: object
      - elasticSearchParams: object
    - vertexAiSearch: object
      - datastore: string. Fully-qualified Vertex AI Search data store resource ID
      - engine: string. Fully-qualified Vertex AI Search engine resource ID
      - filter: string. Filter strings to be passed to the search API
      - maxResults: integer. Number of search results to return (max 10, default 10)
      - dataStoreSpecs: array of object
    - vertexRagStore: object
      - ragCorpora: array of string. Deprecated. Use ragResources instead. Deprecated
      - ragResources: array of object
      - ragRetrievalConfig: object
      - similarityTopK: integer. Number of top k results to return from selected corpora
      - storeContext: boolean. For Gemini Multimodal Live API - memorize interactions
      - vectorDistanceThreshold: number. Only return results with vector distance smaller than threshold
  - codeExecution: object. Enables code execution by the model
  - enterpriseWebSearch: object
    - excludeDomains: array of string. List of domains to exclude (max 2000)
  - googleMaps: object

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: request body (cont. 6)

    - authConfig: object
      - authType: string. One of: AUTH_TYPE_UNSPECIFIED, NO_AUTH, API_KEY_AUTH, HTTP_BASIC_AUTH, GOOGLE_SERVICE_ACCOUNT_AUTH, OAUTH, OIDC_AUTH
      - apiKeyConfig: object
      - googleServiceAccountConfig: object
      - httpBasicAuthConfig: object
      - oauthConfig: object
      - oidcConfig: object
  - urlContext: object. Tool to support URL context retrieval
  - computerUse: object
    - environment: string. The environment being operated. One of: ENVIRONMENT_UNSPECIFIED, ENVIRONMENT_BROWSER
- toolConfig: object
  - functionCallingConfig: object
    - mode: string. Function calling mode. One of: MODE_UNSPECIFIED, AUTO, ANY, NONE, VALIDATED
    - allowedFunctionNames: array of string. Function names to call when mode is ANY
  - retrievalConfig: object
    - latLng: object
      - latitude: number. Latitude in degrees [-90.0, +90.0]
      - longitude: number. Longitude in degrees [-180.0, +180.0]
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

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses

Response 200: Successful streaming response

Content type: text/event-stream. Schema: GeminiGenerationResponse
