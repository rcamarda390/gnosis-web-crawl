---
title: "PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-15.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-17.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses (cont. 1).

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses (cont. 1)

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

## POST /pydanticai/genai/v1beta/models/{model}:streamGenerateContent: responses (cont. 2)

    - severityScore: number. Harm severity score
    - blocked: boolean. Whether content was filtered
    - overwrittenThreshold: string. Overwritten threshold for safety category (for Gemini 2.0 image output with minors detected)
- usageMetadata: object
  - promptTokenCount: integer. Number of tokens in the prompt (includes cached content)
  - candidatesTokenCount: integer. Number of tokens in the response(s)
  - totalTokenCount: integer. Total token count for prompt, response candidates, and tool-use prompts
  - cachedContentTokenCount: integer. Number of tokens in the cached part of the input
  - thoughtsTokenCount: integer. Number of tokens in thoughts output
  - toolUsePromptTokenCount: integer. Number of tokens in tool-use prompts
  - trafficType: string. Traffic type (Pay-As-You-Go or Provisioned Throughput)
  - cacheTokensDetails: array of object. Modalities of the cached content in the request input
    - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
    - tokenCount: integer
  - candidatesTokensDetails: array of object. Modalities returned in the response
    - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
    - tokenCount: integer
  - promptTokensDetails: array of object. Modalities processed in the request input
    - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
    - tokenCount: integer
  - toolUsePromptTokensDetails: array of object. Modalities processed for tool-use request inputs
    - modality: string. The modality (TEXT, IMAGE, AUDIO, etc.)
    - tokenCount: integer
- modelVersion: string. The model version used to generate the response
- responseId: string. Response ID for identifying each response (encoding of event_id)
- createTime: string (date-time). Timestamp when the request was made to the server

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError
