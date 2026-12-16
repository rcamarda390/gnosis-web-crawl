---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/speech: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/speech: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-4.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/audio/speech: responses (cont. 3).

## POST /openai/openai/deployments/{deployment-id}/audio/speech: responses (cont. 3)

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

## POST /openai/openai/deployments/{deployment-id}/audio/transcriptions

Create transcription (Azure OpenAI)

Operation ID: azureCreateTranscription. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string |  |

## POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: request body

Required: yes.

Content type: multipart/form-data. Schema: OpenAITranscriptionRequest

- model: string, required. Model identifier (e.g., whisper-1)
- file: string (binary), required. Audio file to transcribe
- language: string. Language of the audio (ISO 639-1)
- prompt: string. Prompt to guide transcription
- response_format: string. One of: json, text, srt, verbose_json, vtt
- temperature: number
- timestamp_granularities: array of string
- stream: boolean
- fallbacks: array of string

## POST /openai/openai/deployments/{deployment-id}/audio/transcriptions: responses

Response 200: Successful response

Content type: application/json. Schema: TranscriptionResponse
