---
title: "Cursor Integration: POST /cursor/v1beta/models/{model}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/v1beta/models/{model}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-17.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/v1beta/models/{model}: responses (cont. 2).

## POST /cursor/v1beta/models/{model}: responses (cont. 2)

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

## GET /cursor/v1beta/models/{model}/operations/{operation_id}

Gemini video operation polling (Cursor mount)

Operation ID: cursorGeminiRetrieveVideoOperation. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /cursor/v1beta/models/{model}/operations/{operation_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | path | yes | string |  |
| operation_id | path | yes | string |  |

### GET /cursor/v1beta/models/{model}/operations/{operation_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v2/chat

Cohere chat (Cursor mount)

Operation ID: cursorCohereChat. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v2/chat: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/v2/chat: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v2/embed

Cohere embed (Cursor mount)

Operation ID: cursorCohereEmbed. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v2/embed: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/v2/embed: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v2/rerank

Cohere rerank (Cursor mount)

Operation ID: cursorCohereRerank. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/v2/rerank: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/v2/rerank: responses

Response 200: Successful response

Content type: application/json. Schema: object
