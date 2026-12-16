---
title: "GenAI Integration: POST /genai/v1beta/models/{model}:predict: request body (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: POST /genai/v1beta/models/{model}:predict: request body (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-16.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-18.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: POST /genai/v1beta/models/{model}:predict: request body (cont. 6).

## POST /genai/v1beta/models/{model}:predict: request body (cont. 6)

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

## POST /genai/v1beta/models/{model}:predict: responses

Response 200: Successful response. Returns JSON with generated image data in candidates[0].content.parts[0].inlineData. When streaming, events are sent via Server-Sent Events (SSE).

Content type: application/json, text/event-stream. Schema: GeminiGenerationResponse

## POST /genai/v1beta/models/{model}:predict: responses (cont. 1)

- candidates: array of object
  - content: GeminiContent
    - (fields of GeminiContent listed above)
  - finishReason: string. One of: FINISH_REASON_UNSPECIFIED, STOP, MAX_TOKENS, SAFETY, RECITATION, LANGUAGE, OTHER, BLOCKLIST, PROHIBITED_CONTENT, SPII, MALFORMED_FUNCTION_CALL, IMAGE_SAFETY, UNEXPECTED_TOOL_CALL
  - finishMessage: string. Human-readable finish message
  - tokenCount: integer. Number of tokens for this candidate
  - safetyRatings: array of object
    - category: string. Harm category
    - probability: string. Harm probability level
    - probabilityScore: number. Harm probability score
    - severity: string. Harm severity level
    - severityScore: number. Harm severity score
    - blocked: boolean. Whether content was filtered
    - overwrittenThreshold: string. Overwritten threshold for safety category (for Gemini 2.0 image output with minors detected)
  - citationMetadata: object. Source attribution of the generated content
  - index: integer. Index of the candidate
  - groundingMetadata: object. Metadata specifying sources used to ground generated content
  - urlContextMetadata: object
    - urlMetadata: array of object
      - retrievedUrl: string
      - urlRetrievalStatus: string
  - avgLogprobs: number. Average log probability score of the candidate
  - logprobsResult: object
    - chosenCandidates: array of object
      - token: string. The candidate's token string value
      - tokenId: integer. The candidate's token ID value
      - logProbability: number. The candidate's log probability
    - topCandidates: array of object
      - candidates: array of object
- promptFeedback: object
  - blockReason: string
  - blockReasonMessage: string. Human-readable block reason message
  - safetyRatings: array of object
    - category: string. Harm category
    - probability: string. Harm probability level
    - probabilityScore: number. Harm probability score
    - severity: string. Harm severity level
