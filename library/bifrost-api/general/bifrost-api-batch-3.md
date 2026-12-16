---
title: "Batch: GET /v1/batches: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Batch: GET /v1/batches: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-batch.md
  - by-subject/bifrost-api/general/bifrost-api-batch-2.md
  - by-subject/bifrost-api/general/bifrost-api-batch-4.md
---

# Batch

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#batch · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Batch: GET /v1/batches: responses (cont. 3).

## GET /v1/batches: responses (cont. 3)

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
- first_id: string
- last_id: string
- has_more: boolean
- next_cursor: string
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/batches

Create a batch job

Creates a batch job for asynchronous processing.

Operation ID: createBatch. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/batches: request body

Required: yes.

Content type: application/json. Schema: BatchCreateRequest

- model: string, required. Model in provider/model format
- input_file_id: string. OpenAI-style file ID
- requests: array of object. Anthropic-style inline requests
  - custom_id: string, required
  - method: string
  - url: string
  - body: object
  - params: object
- endpoint: string. One of: /v1/chat/completions, /v1/embeddings, /v1/completions, /v1/responses, /v1/messages
- completion_window: string. e.g., "24h"
- metadata: object, map of string to string

## POST /v1/batches: responses

Response 200: Successful response

Content type: application/json. Schema: BatchCreateResponse
