---
title: "Responses: POST /v1/responses: responses (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Responses: POST /v1/responses: responses (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-responses.md
  - by-subject/bifrost-api/general/bifrost-api-responses-8.md
  - by-subject/bifrost-api/general/bifrost-api-responses-10.md
---

# Responses

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Responses: POST /v1/responses: responses (cont. 11).

## POST /v1/responses: responses (cont. 11)

    - text: string, required
  - encrypted_content: string
- content_index: integer
- item_id: string
- part: object
  - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
  - file_id: string
  - text: string
  - signature: string
  - image_url: string
  - detail: string
  - file_data: string
  - file_url: string
  - filename: string
  - file_type: string
  - input_audio: object
    - format: string, required. One of: mp3, wav
    - data: string, required
  - annotations: array of object
    - type: string. One of: file_citation, url_citation, container_file_citation, file_path
    - index: integer
    - file_id: string
    - text: string
    - start_index: integer
    - end_index: integer
    - filename: string
    - title: string
    - url: string
    - container_id: string
  - logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
    - top_logprobs: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
  - refusal: string
  - cache_control: CacheControl. Cache control settings for content blocks
    - (fields of CacheControl listed above)
- delta: string
- signature: string
- logprobs: array of object
  - bytes: array of integer
  - logprob: number
  - token: string
  - top_logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
- text: string
- refusal: string
- arguments: string
- partial_image_b64: string
- partial_image_index: integer
- annotation: object
  - type: string. One of: file_citation, url_citation, container_file_citation, file_path
  - index: integer
  - file_id: string
  - text: string
  - start_index: integer
  - end_index: integer
  - filename: string
  - title: string
  - url: string
  - container_id: string
- annotation_index: integer
- code: string
- message: string
- param: string

## POST /v1/responses: responses (cont. 12)

- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError

Response 500: Internal server error. Headers: x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-request-id. Schema: BifrostError

## GET /v1/responses/{response_id}

Retrieve a response

Retrieves a stored response by ID.

Operation ID: retrieveResponse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.
