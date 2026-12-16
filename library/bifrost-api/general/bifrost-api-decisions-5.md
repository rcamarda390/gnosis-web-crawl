---
title: "Decisions: POST /v1/decisions: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Decisions: POST /v1/decisions: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-decisions.md
  - by-subject/bifrost-api/general/bifrost-api-decisions-4.md
---

# Decisions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Decisions: POST /v1/decisions: responses (cont. 5).

## POST /v1/decisions: responses (cont. 5)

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
    - guardrail_debug: BifrostGuardrailMetadata. Guardrail judge calls and matches recorded for a request.
      - judge_calls: array of BifrostGuardrailJudgeCall. Billable guardrail judge invocations (LLM-backed guardrail providers)
      - detections: array of BifrostGuardrailDetection. Guardrail matches. Enforced rules record detect-only matches; output-monitor rules record every match they see, with the action enforcement would have taken.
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
  - routing: object. Laya only. The checkpoint that answered and why, passed through untouched
- variant 2: DecisionMapFormResponse. Response to a map-form request, with answers keyed by question name.

## POST /v1/decisions: responses (cont. 6)

  - id: string. Unique identifier for the decision response
  - model: string, required. Model that performed the decision
  - answers: object, map of string to DecisionMapAnswer, required. Map matching question identifiers to answers. Every requested question produces an answer.
    - kind: string, required. The question's decision kind. One of: noul, choice, score, box
    - value: one of: number, string, object, required. The decided value. A number in [0,1] for noul, an option string for choice, a numeric rubric score for score, the box's edges for box.
      - variant 3: object. Box answers. Each edge is a fraction from 0 to 1 of the image's height (top, bottom) or width (left, right), measured from its top-left
    - confidence: number. Model confidence for this answer, when supplied
    - probabilities: object, map of string to number. Probability distribution over options or levels, when supplied
    - legend: object, map of string to string. Legend mapping levels to descriptions, when supplied
    - answer_confidence: number. Laya only. Calibrated probability of the reported answer
    - action: object. Laya only. Action head output, e.g. {"act_probability":1.0}, passed through untouched
    - abstention: string. Laya only, when min_confidence is set. Whether the answer cleared the threshold. One of: passed, abstained, unevaluated
    - abstention_threshold: number. Laya only, when min_confidence is set. The threshold the answer was gated on
    - low_confidence: boolean. Laya only, when min_confidence is set. True when the answer fell below the threshold
  - usage: BifrostLLMUsage. Token usage information
    - (fields of BifrostLLMUsage listed above)
  - extra_fields: BifrostResponseExtraFields. Additional fields included in responses
    - (fields of BifrostResponseExtraFields listed above)
  - routing: object. Laya only. The checkpoint that answered and why, passed through untouched

Response 400: Bad request. Schema: BifrostError

## POST /v1/decisions: responses (cont. 7)

Response 500: Internal server error. Schema: BifrostError
