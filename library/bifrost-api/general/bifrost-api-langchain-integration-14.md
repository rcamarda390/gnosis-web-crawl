---
title: "LangChain Integration: POST /langchain/genai/v1beta/models/{model}:generateContent: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use LangChain Integration: POST /langchain/genai/v1beta/models/{model}:generateContent: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-13.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-15.md
---

# LangChain Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LangChain Integration: POST /langchain/genai/v1beta/models/{model}:generateContent: responses (cont. 2).

## POST /langchain/genai/v1beta/models/{model}:generateContent: responses (cont. 2)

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

## POST /langchain/genai/v1beta/models/{model}:streamGenerateContent

Stream generate content (LangChain - Gemini format)

Streams content generation using Google Gemini-compatible format via LangChain.

Operation ID: langchainGeminiStreamGenerateContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /langchain/genai/v1beta/models/{model}:streamGenerateContent: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string | Model name with action |

## POST /langchain/genai/v1beta/models/{model}:streamGenerateContent: request body

Required: yes.

Content type: application/json. Schema: GeminiGenerationRequest
