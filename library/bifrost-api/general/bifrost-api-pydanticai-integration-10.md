---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-9.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-11.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 4).

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 4)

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

## POST /pydanticai/genai/v1beta/models/{model}:generateContent: request body (cont. 5)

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
