---
title: "Bedrock Integration: POST /bedrock/model/{modelId}/converse: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: POST /bedrock/model/{modelId}/converse: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-3.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-5.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: POST /bedrock/model/{modelId}/converse: parameters.

## POST /bedrock/model/{modelId}/converse: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Model ID (e.g., anthropic.claude-3-sonnet-20240229-v1:0) |

## POST /bedrock/model/{modelId}/converse: request body

Required: yes.

Content type: application/json. Schema: BedrockConverseRequest

## POST /bedrock/model/{modelId}/converse: request body (cont. 1)

- messages: array of BedrockMessage. Array of messages for the conversation
  - role: string, required. One of: user, assistant
  - content: array of BedrockContentBlock, required
    - text: string
    - image: object
      - format: string. One of: jpeg, png, gif, webp
      - source: object
    - document: object
      - format: string. One of: pdf, csv, doc, docx, xls, xlsx, html, txt, md
      - name: string
      - source: object
    - toolUse: object
      - toolUseId: string
      - name: string
      - input: object
    - toolResult: object
      - toolUseId: string
      - content: array of BedrockContentBlock
      - status: string. One of: success, error
    - guardContent: object
      - text: object
    - reasoningContent: object
      - reasoningText: object
    - json: object. JSON content for tool call results
    - cachePoint: object
      - type: string. One of: default
- system: array of object. System messages/prompts
  - text: string
  - guardContent: object
    - text: object
      - text: string
      - qualifiers: array of string
  - cachePoint: object
    - type: string. One of: default
- inferenceConfig: object
  - maxTokens: integer
  - temperature: number
  - topP: number
  - stopSequences: array of string
- toolConfig: object
  - tools: array of object
    - toolSpec: object
      - name: string
      - description: string
      - inputSchema: object
    - cachePoint: object
      - type: string. One of: default
  - toolChoice: object
    - auto: object
    - any: object
    - tool: object
      - name: string
- guardrailConfig: object
  - guardrailIdentifier: string
  - guardrailVersion: string
  - trace: string. One of: enabled, disabled
- additionalModelRequestFields: object. Model-specific parameters
- additionalModelResponseFieldPaths: array of string
- performanceConfig: object
  - latency: string. One of: standard, optimized
- promptVariables: object, map of string to object
  - text: string

## POST /bedrock/model/{modelId}/converse: request body (cont. 2)

- requestMetadata: object, map of string to string
- serviceTier: object
  - type: string. One of: reserved, priority, default, flex
- fallbacks: array of string

## POST /bedrock/model/{modelId}/converse: responses

Response 200: Successful response

Content type: application/json. Schema: BedrockConverseResponse

- output: object
  - message: BedrockMessage
    - (fields of BedrockMessage listed above)
- stopReason: string. One of: end_turn, tool_use, max_tokens, stop_sequence, guardrail_intervened, content_filtered
- usage: object
  - inputTokens: integer
  - outputTokens: integer
  - totalTokens: integer
  - cacheReadInputTokens: integer
  - cacheWriteInputTokens: integer
- metrics: object
  - latencyMs: integer
- additionalModelResponseFields: object
- trace: object
- performanceConfig: object
  - latency: string. One of: standard, optimized
- serviceTier: object
  - type: string. One of: reserved, priority, default, flex

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError

## POST /bedrock/model/{modelId}/converse-stream

Stream converse with model (Bedrock format)

Streams messages from a model using AWS Bedrock Converse API format.

Operation ID: bedrockConverseStream. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /bedrock/model/{modelId}/converse-stream: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Model ID (e.g., anthropic.claude-3-sonnet-20240229-v1:0) |

## POST /bedrock/model/{modelId}/converse-stream: request body

Required: yes.

Content type: application/json. Schema: BedrockConverseRequest
