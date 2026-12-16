---
title: "Images: POST /v1/images/edits: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/edits: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-5.md
  - by-subject/bifrost-api/general/bifrost-api-images-7.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/edits: responses (cont. 5).

## POST /v1/images/edits: responses (cont. 5)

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
Streaming response chunk for image edit. Sent via Server-Sent Events (SSE) when stream=true.

## POST /v1/images/edits: responses (cont. 6)

- id: string. Request identifier
- type: string. Type of stream event. One of: image_edit.partial_image, image_edit.completed, error
- partial_image_index: integer. Index of the partial image chunk
- sequence_number: integer. Sequence number for event ordering within the stream
- b64_json: string. Base64-encoded chunk of image data; optional
- url: string (uri). Optional public URL to the image chunk
- created_at: integer (int64). Timestamp when chunk was created
- size: string. Size of the image
- quality: string. Quality setting used
- background: string. Background type used
- output_format: string. Output format used. One of: png, webp, jpeg
- revised_prompt: string. Revised prompt
- usage: object. Token usage
  - input_tokens: integer. Number of input tokens
  - input_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
  - total_tokens: integer. Total tokens used
  - output_tokens: integer. Number of output tokens
  - output_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
- error: BifrostError. Error response from Bifrost
  - event_id: string
  - type: string
  - is_bifrost_error: boolean
  - status_code: integer
  - error: ErrorField
    - type: string
    - code: string
    - message: string
    - param: string
    - event_id: string
  - extra_fields: BifrostErrorExtraFields
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
      - (fields of RoutingInfo listed above)
