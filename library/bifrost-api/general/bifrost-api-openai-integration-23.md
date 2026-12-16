---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-22.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-24.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 3).

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 3)

- store: boolean
- temperature: number
- text: object
  - format: object
    - type: string, required. One of: text, json_schema, json_object
    - name: string
    - schema: object
    - strict: boolean
  - verbosity: string. One of: low, medium, high
- top_logprobs: integer
- top_p: number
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
    - (fields of CacheControl listed above)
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

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 4)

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
- usage: object
  - input_tokens: integer
  - input_tokens_details: object
    - text_tokens: integer
    - audio_tokens: integer
    - image_tokens: integer
    - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit), billed at the reduced cache-read rate. Already included in the parent input_tokens total.
    - cached_write_tokens: integer. Tokens written to the prompt cache on this request, billed at the cache-creation rate. Already included in the parent input_tokens total. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
  - output_tokens: integer
  - output_tokens_details: object
    - text_tokens: integer
    - accepted_prediction_tokens: integer
    - audio_tokens: integer
    - reasoning_tokens: integer
    - rejected_prediction_tokens: integer
    - citation_tokens: integer
    - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
  - total_tokens: integer
  - cost: BifrostCost. Cost breakdown for the request
    - input_tokens_cost: number
    - output_tokens_cost: number
    - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
    - citation_tokens_cost: number. Cost for citation tokens
    - search_queries_cost: number. Cost for web search queries
    - request_cost: number
    - total_cost: number
- tool_usage: object. Server-side tool call counts.
  - web_search: object
    - num_requests: integer. Number of billable web search calls.
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
