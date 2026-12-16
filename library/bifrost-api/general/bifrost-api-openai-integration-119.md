---
title: "OpenAI Integration: POST /openai/v1/responses/{response_id}/cancel: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/responses/{response_id}/cancel: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-118.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-120.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/responses/{response_id}/cancel: responses (cont. 7).

## POST /openai/v1/responses/{response_id}/cancel: responses (cont. 7)

  - chunk_index: integer. Index of the chunk for streaming responses, 0 otherwise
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

## POST /openai/v1/responses/{response_id}/cancel: responses (cont. 8)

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
- search_results: array of PerplexitySearchResult
  - title: string
  - url: string
  - date: string
  - last_updated: string
  - snippet: string
  - source: string
- videos: array of PerplexityVideoResult
  - url: string
  - thumbnail_url: string
  - thumbnail_width: integer
  - thumbnail_height: integer
  - duration: number
- citations: array of string

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/responses/{response_id}/input_items

List response input items (OpenAI format)

Lists the input items of a stored response.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/responses/{response_id}/input_items).

Operation ID: openaiListResponseInputItems. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.
