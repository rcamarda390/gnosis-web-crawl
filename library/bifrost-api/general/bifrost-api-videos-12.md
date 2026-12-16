---
title: "Videos: GET /v1/videos/{video_id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: GET /v1/videos/{video_id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-11.md
  - by-subject/bifrost-api/general/bifrost-api-videos-13.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: GET /v1/videos/{video_id}: responses (cont. 4).

## GET /v1/videos/{video_id}: responses (cont. 4)

  - raw_request: any. Raw provider request, when raw request capture is enabled
  - raw_response: any. Raw provider response, when raw response capture is enabled
  - cache_debug: BifrostCacheDebug
    - cache_hit: boolean
    - cache_id: string
    - hit_type: string
    - requested_provider: string
    - requested_model: string
    - provider_used: string
    - model_used: string
    - input_tokens: integer
    - threshold: number
    - similarity: number
    - cache_hit_latency: integer (int64). Milliseconds spent serving a cache hit. Set only on a hit.
  - routing_metadata: object. Billable internal calls the routing plugin made while classifying the request's complexity
    - calls: array of object
      - request_type: string
      - provider_used: string
      - model_used: string
      - input_tokens: integer
      - output_tokens: integer
      - count_toward_budgets: boolean
  - guardrail_debug: BifrostGuardrailMetadata. Guardrail judge calls and matches recorded for a request.
    - judge_calls: array of BifrostGuardrailJudgeCall. Billable guardrail judge invocations (LLM-backed guardrail providers)
      - phase: string
      - rule_id: integer
      - rule_name: string
      - guardrail_name: string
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

## GET /v1/videos/{video_id}: responses (cont. 5)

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

Response 404: Video not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /v1/videos/{video_id}

Delete a video generation job

Deletes a video generation job and its associated assets.
This operation cannot be undone.

Operation ID: videoDelete. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## DELETE /v1/videos/{video_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string | Video ID in format id:provider (e.g., video_abc123:openai) |
