---
title: "OpenAI Integration: POST /openai/v1/batches/{batch_id}/cancel: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/batches/{batch_id}/cancel: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-41.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-43.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/batches/{batch_id}/cancel: responses (cont. 3).

## POST /openai/v1/batches/{batch_id}/cancel: responses (cont. 3)

      - guardrail_provider: string
      - action: string
      - reason: string
      - judge_provider: string
      - judge_model: string
      - judge_request_type: string
      - prompt_tokens: integer
      - prompt_tokens_details: object
      - completion_tokens: integer
      - completion_tokens_details: object
      - total_tokens: integer
    - detections: array of BifrostGuardrailDetection. Guardrail matches. Enforced rules record detect-only matches; output-monitor rules record every match they see, with the action enforcement would have taken.
      - phase: string. Phase the match was found in (input, output, or mcp-<source>)
      - rule_id: integer
      - rule_name: string
      - guardrail_name: string. Guardrail profile that matched
      - guardrail_provider: string. Guardrail provider type of the profile (for example regex or bedrock)
      - reason: string
      - assessments: array of string. Sanitized policy categories; never the matched text
      - action: string. What the guardrail did, or would have done when the rule only monitors. One of: detect, block, redact, transform
      - enforced: boolean. False when an output-monitor rule recorded the match without acting on it
  - parse_errors: array of object. Errors hit while parsing JSONL batch results
    - code: string
    - message: string
    - param: string
    - line: integer
  - converted_request_type: string
  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/chat/completions

Create chat completion (OpenAI format)

Creates a chat completion using OpenAI-compatible format.
Supports streaming via SSE.

Async inference: Send x-bf-async: true to submit the request as a background job and receive a job ID immediately. Poll with x-bf-async-id: <job-id> to retrieve the result. When the job is still processing, the response will have an empty choices array. When completed, choices will contain the full result. See [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) for details.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/chat/completions).

Operation ID: openaiCreateChatCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/chat/completions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async | header | no | string | Set to true to submit this request as an async job. Returns immediately with a job ID. Not compatible with streaming. One of: true |
| x-bf-async-id | header | no | string | Poll for results of a previously submitted async job by providing the job ID returned from the initial async request. |
| x-bf-async-job-result-ttl | header | no | integer | Override the default result TTL in seconds. Results expire after this duration from completion time. Default: 3600 |

## POST /openai/v1/chat/completions: request body

Required: yes.

Content type: application/json. Schema: OpenAIChatRequest
