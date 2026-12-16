---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-20.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-22.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: request body (cont. 2).

## POST /openai/openai/deployments/{deployment-id}/responses: request body (cont. 2)

      - schema: object
      - strict: boolean
- tool_choice: one of: string, object
  - variant 2: object
    - type: string, required. One of: none, auto, any, required, function, allowed_tools, file_search, web_search_preview, computer_use_preview, code_interpreter, image_generation, mcp, custom
    - mode: string
    - name: string
    - server_label: string
    - tools: array of object
      - type: string, required. One of: function, mcp, image_generation
      - name: string
      - server_label: string
- tools: array of object
  - type: string, required. One of: function, file_search, computer_use_preview, web_search, web_fetch, mcp, code_interpreter, image_generation, local_shell, custom, web_search_preview, memory, tool_search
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

## POST /openai/openai/deployments/{deployment-id}/responses: request body (cont. 3)

  - size: string
  - format: object
- top_p: number
- truncation: string. One of: auto, disabled
- user: string
- fallbacks: array of string

## POST /openai/openai/deployments/{deployment-id}/responses: responses

Response 200: Successful response

Content type: application/json. Schema: ResponsesResponse
