---
title: "Bedrock Integration: POST /bedrock/model/{modelId}/invoke-with-response-stream"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: POST /bedrock/model/{modelId}/invoke-with-response-stream."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-6.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: POST /bedrock/model/{modelId}/invoke-with-response-stream.

## POST /bedrock/model/{modelId}/invoke-with-response-stream

Invoke model with streaming (Bedrock format)

Invokes a model with streaming using AWS Bedrock InvokeModelWithResponseStream API format.

Operation ID: bedrockInvokeModelStream. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /bedrock/model/{modelId}/invoke-with-response-stream: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string | Model ID (e.g., anthropic.claude-3-sonnet-20240229-v1:0) |

### POST /bedrock/model/{modelId}/invoke-with-response-stream: request body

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

### POST /bedrock/model/{modelId}/invoke-with-response-stream: responses

Response 200: Successful streaming response

Content type: application/x-amz-eventstream. Schema: object
AWS event stream format

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError
