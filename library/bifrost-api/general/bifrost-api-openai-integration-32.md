---
title: "OpenAI Integration: POST /openai/v1/audio/transcriptions: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/audio/transcriptions: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-31.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-33.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/audio/transcriptions: responses (cont. 4).

## POST /openai/v1/audio/transcriptions: responses (cont. 4)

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
Content type: text/event-stream. Schema: object

## POST /openai/v1/audio/transcriptions: responses (cont. 5)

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

## GET /openai/v1/batches

List batch jobs (OpenAI format)

Lists batch processing jobs.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/batches).

Operation ID: openaiListBatches. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /openai/v1/batches: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of batches to return Default: 30 |
| after | query | no | string | Cursor for pagination |
| provider | query | no | string | Filter by provider |
