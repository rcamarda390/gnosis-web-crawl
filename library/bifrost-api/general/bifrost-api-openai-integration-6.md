---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-5.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-7.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: responses (cont. 5).

## POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: responses (cont. 5)

- type: string. One of: transcript.text.delta, transcript.text.done
- delta: string
- logprobs: array of object
  - token: string
  - logprob: number
  - bytes: array of integer
- text: string
- usage: object
  - type: string. One of: tokens, duration
  - input_tokens: integer
  - input_token_details: object
    - text_tokens: integer
    - audio_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
  - seconds: integer
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/openai/deployments/{deployment-id}/chat/completions

Create chat completion (Azure OpenAI)

Creates a chat completion using Azure OpenAI deployment.

Operation ID: azureCreateChatCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/chat/completions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string | Azure API version |

## POST /openai/openai/deployments/{deployment-id}/chat/completions: request body

Required: yes.

Content type: application/json. Schema: OpenAIChatRequest

## POST /openai/openai/deployments/{deployment-id}/chat/completions: request body (cont. 1)

- model: string, required. Model identifier (e.g., gpt-4, gpt-3.5-turbo)
- messages: array of OpenAIMessage, required. List of messages in the conversation
  - role: string, required. One of: system, user, assistant, tool, developer
  - name: string
  - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - variant 2: array of object
      - type: string, required. One of: text, image_url, input_audio, file, refusal
      - text: string
      - refusal: string
      - image_url: object
      - input_audio: object
      - file: object
      - cache_control: CacheControl. Cache control settings for content blocks
  - tool_call_id: string. For tool messages
  - refusal: string
  - reasoning: string
  - annotations: array of object
    - type: string
    - url_citation: object
      - start_index: integer
      - end_index: integer
      - title: string
      - url: string
      - sources: object
      - type: string
  - tool_calls: array of object
    - index: integer
    - type: string
    - id: string
    - function: object, required
      - name: string
      - arguments: string
- stream: boolean. Whether to stream the response
- max_tokens: integer. Maximum tokens to generate (legacy, use max_completion_tokens)
- max_completion_tokens: integer. Maximum tokens to generate
- temperature: number
- top_p: number
- frequency_penalty: number
- presence_penalty: number
- logit_bias: object, map of string to number
- logprobs: boolean
- top_logprobs: integer
- n: integer
- stop: one of: string, array of string
- seed: integer
- user: string
- tools: array of object
  - type: string, required. One of: function, custom
  - function: object
    - name: string, required
    - description: string
    - parameters: object
      - type: string
      - description: string
      - required: array of string
      - properties: object
      - enum: array of string
      - additionalProperties: boolean
    - strict: boolean
