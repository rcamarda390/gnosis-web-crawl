---
title: "Cursor Integration: POST /cursor/model/{modelId}/converse-stream: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/model/{modelId}/converse-stream: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-3.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/model/{modelId}/converse-stream: request body (cont. 1).

## POST /cursor/model/{modelId}/converse-stream: request body (cont. 1)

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

## POST /cursor/model/{modelId}/converse-stream: request body (cont. 2)

- requestMetadata: object, map of string to string
- serviceTier: object
  - type: string. One of: reserved, priority, default, flex
- fallbacks: array of string

## POST /cursor/model/{modelId}/converse-stream: responses

Response 200: AWS event stream of converse chunks.

Content type: application/vnd.amazon.eventstream. Schema: string (binary)

## POST /cursor/model/{modelId}/count-tokens

Bedrock count tokens (Cursor mount)

Operation ID: cursorBedrockCountTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/model/{modelId}/count-tokens: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string |  |

### POST /cursor/model/{modelId}/count-tokens: request body

Required: yes.

Content type: application/json. Schema: object

- input: object
  - converse: object

### POST /cursor/model/{modelId}/count-tokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- inputTokens: integer

## POST /cursor/model/{modelId}/invoke

Bedrock invoke (Cursor mount)

Operation ID: cursorBedrockInvoke. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/model/{modelId}/invoke: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string |  |

### POST /cursor/model/{modelId}/invoke: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/model/{modelId}/invoke: responses

Response 200: Bedrock invoke response (raw model output).

Content type: application/json. Schema: object
