---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-10.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-12.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/chat/completions: responses (cont. 8).

## POST /openai/openai/deployments/{deployment-id}/chat/completions: responses (cont. 8)

Response 500: Internal server error. Schema: BifrostError

## POST /openai/openai/deployments/{deployment-id}/completions

Create text completion (Azure OpenAI)

Operation ID: azureCreateTextCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/completions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string |  |

## POST /openai/openai/deployments/{deployment-id}/completions: request body

Required: yes.

Content type: application/json. Schema: OpenAITextCompletionRequest

- model: string, required. Model identifier
- prompt: one of: string, array of string, required. The prompt(s) to generate completions for
- stream: boolean. Whether to stream the response
- max_tokens: integer
- temperature: number
- top_p: number
- frequency_penalty: number
- presence_penalty: number
- logit_bias: object, map of string to number
- logprobs: integer
- n: integer
- stop: one of: string, array of string
- suffix: string
- echo: boolean
- best_of: integer
- user: string
- seed: integer
- fallbacks: array of string

## POST /openai/openai/deployments/{deployment-id}/completions: responses

Response 200: Successful response

Content type: application/json. Schema: TextCompletionResponse

## POST /openai/openai/deployments/{deployment-id}/completions: responses (cont. 1)

- id: string
- choices: array of object
  - index: integer
  - finish_reason: string
  - log_probs: object
    - content: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
      - top_logprobs: array of object
    - refusal: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
    - text_offset: array of integer
    - token_logprobs: array of number
    - tokens: array of string
    - top_logprobs: array of object, map of string to number
  - text: string. For text completions
  - message: ChatMessage. For non-streaming chat completions
    - role: string, required. One of: assistant, user, system, tool, developer
    - name: string
    - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - tool_call_id: string. For tool messages
    - refusal: string
    - audio: object
      - id: string
      - data: string
      - expires_at: integer
      - transcript: string
    - reasoning: string
    - reasoning_details: array of object
      - id: string
      - index: integer
      - type: string. One of: reasoning.summary, reasoning.encrypted, reasoning.text
      - summary: string
      - text: string
      - signature: string
      - data: string
    - annotations: array of object
      - type: string
      - url_citation: object
    - tool_calls: array of object
      - index: integer
      - type: string
      - id: string
      - function: object, required
  - delta: object. For streaming chat completions
    - role: string
    - content: string
    - refusal: string
    - audio: object
      - id: string
      - data: string
      - expires_at: integer
      - transcript: string
    - reasoning: string
    - reasoning_details: array of object
      - id: string
      - index: integer
      - type: string. One of: reasoning.summary, reasoning.encrypted, reasoning.text
      - summary: string
      - text: string
