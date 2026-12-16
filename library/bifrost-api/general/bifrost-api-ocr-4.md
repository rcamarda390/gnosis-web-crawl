---
title: "OCR: POST /v1/ocr: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OCR: POST /v1/ocr: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-ocr.md
  - by-subject/bifrost-api/general/bifrost-api-ocr-3.md
---

# OCR

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OCR: POST /v1/ocr: responses (cont. 5).

## POST /v1/ocr: responses (cont. 5)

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
