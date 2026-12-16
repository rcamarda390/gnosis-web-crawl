---
title: "Responses: POST /v1/responses: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Responses: POST /v1/responses: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-responses.md
  - by-subject/bifrost-api/general/bifrost-api-responses-2.md
  - by-subject/bifrost-api/general/bifrost-api-responses-4.md
---

# Responses

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Responses: POST /v1/responses: request body (cont. 3).

## POST /v1/responses: request body (cont. 3)

  - name: string
  - description: string
  - async: boolean
  - cache_control: CacheControl. Cache control settings for content blocks
    - type: string. One of: ephemeral
    - ttl: string. Time to live (e.g., "1m", "1h")
  - parameters: object
    - type: string
    - description: string
    - required: array of string
    - properties: object
    - enum: array of string
    - additionalProperties: boolean
  - strict: boolean
  - output_schema: object
  - vector_store_ids: array of string
  - filters: object
  - max_num_results: integer
  - ranking_options: object
  - display_height: integer
  - display_width: integer
  - environment: string
  - enable_zoom: boolean
  - search_context_size: string
  - user_location: object
  - server_label: string
  - server_url: string
  - tunnel_id: string
  - allowed_tools: one of: array of string, object
  - authorization: string
  - connector_id: string
  - headers: object, map of string to string
  - require_approval: object
  - server_description: string
  - container: object
  - background: string
  - input_fidelity: string
  - input_image_mask: object
  - moderation: string
  - output_compression: integer
  - output_format: string
  - partial_images: integer
  - quality: string
  - size: string
  - format: object
- truncation: string

## POST /v1/responses: responses

Response 200: Successful response. Headers: x-bifrost-cache-hit, x-bifrost-cache-hit-latency-ms, x-bifrost-cache-hit-type, x-bifrost-cache-id, x-bifrost-cache-input-tokens, x-bifrost-cache-model-used, x-bifrost-cache-provider-used, x-bifrost-cache-requested-model, x-bifrost-cache-requested-provider, x-bifrost-cache-similarity, x-bifrost-cache-threshold, x-bifrost-fallback-index, x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-bifrost-upstream-latency-ms, x-request-id

Content type: application/json. Schema: ResponsesResponse
