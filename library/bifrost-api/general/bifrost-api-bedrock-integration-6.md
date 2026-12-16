---
title: "Bedrock Integration: POST /bedrock/model/{modelId}/count-tokens"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: POST /bedrock/model/{modelId}/count-tokens."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-5.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-7.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: POST /bedrock/model/{modelId}/count-tokens.

## POST /bedrock/model/{modelId}/count-tokens

Count tokens (Bedrock format)

Counts tokens for a Converse-style request using AWS Bedrock format.
The request body must include input.converse with a complete Converse
payload; only Converse-shaped input is supported.

Operation ID: bedrockCountTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /bedrock/model/{modelId}/count-tokens: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Bedrock model identifier (e.g. anthropic.claude-3-5-sonnet-20240620-v1:0). |

### POST /bedrock/model/{modelId}/count-tokens: request body

Required: yes.

Content type: application/json. Schema: object

- input: object, required
  - converse: object, required. Converse-shaped request used to compute the token count.

### POST /bedrock/model/{modelId}/count-tokens: responses

Response 200: Successful response

Content type: application/json. Schema: object

- inputTokens: integer. Number of input tokens that would be billed for this request.

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError

## POST /bedrock/model/{modelId}/invoke

Invoke model (Bedrock format)

Invokes a model using AWS Bedrock InvokeModel API format.
Accepts raw model-specific request body.

Operation ID: bedrockInvokeModel. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /bedrock/model/{modelId}/invoke: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Model ID (e.g., anthropic.claude-3-sonnet-20240229-v1:0) |

### POST /bedrock/model/{modelId}/invoke: request body

Required: yes.

Content type: application/json. Schema: BedrockInvokeRequest
Raw model invocation request. The body format depends on the model provider. For Anthropic models, use Anthropic format. For other models, use their native format.

- prompt: string. Text prompt to complete
- max_tokens: integer
- max_tokens_to_sample: integer. Anthropic-style max tokens
- temperature: number
- top_p: number
- top_k: integer
- stop: array of string
- stop_sequences: array of string. Anthropic-style stop sequences
- messages: array of object. For Claude 3 models
- system: one of: string, array of string. System prompt (string or array of strings)
- anthropic_version: string

### POST /bedrock/model/{modelId}/invoke: responses

Response 200: Successful response

Content type: application/json. Schema: BedrockInvokeResponse
Raw model response. Format depends on the model provider.

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError
