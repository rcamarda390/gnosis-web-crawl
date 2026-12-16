---
title: "Embeddings: POST /v1/embeddings: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#embeddings
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Embeddings: POST /v1/embeddings: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-embeddings.md
  - by-subject/bifrost-api/general/bifrost-api-embeddings-3.md
---

# Embeddings

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#embeddings · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Embeddings: POST /v1/embeddings: responses (cont. 5).

## POST /v1/embeddings: responses (cont. 5)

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

## POST /v1/embeddings: responses (cont. 6)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError

Response 500: Internal server error. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError
