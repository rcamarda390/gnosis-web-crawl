---
title: "OpenAI Integration: DELETE /openai/v1/responses/{response_id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: DELETE /openai/v1/responses/{response_id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-114.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-116.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: DELETE /openai/v1/responses/{response_id}: responses (cont. 4).

## DELETE /openai/v1/responses/{response_id}: responses (cont. 4)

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

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/responses/{response_id}/cancel

Cancel a response (OpenAI format)

Cancels an in-flight response. Only responses created with background: true
can be cancelled.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/responses/{response_id}/cancel).

Operation ID: openaiCancelResponse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/responses/{response_id}/cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| response_id | path | yes | string | The ID of the response to cancel |
| provider | query | no | string | Provider the response was created with (defaults to openai) |

## POST /openai/v1/responses/{response_id}/cancel: responses

Response 200: Successful response

Content type: application/json. Schema: ResponsesResponse
