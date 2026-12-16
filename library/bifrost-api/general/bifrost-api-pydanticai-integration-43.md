---
title: "PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-42.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-44.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/responses/input_tokens: request body (cont. 1).

## POST /pydanticai/v1/responses/input_tokens: request body (cont. 1)

- access_programs: AccessPrograms. OpenAI trusted-access programs (Daybreak). On a request, selects the program the request runs under; it is forwarded only to OpenAI and dropped for every other provider. Members other than cyber, and a cyber that is not one of the listed values, are forwarded to OpenAI as sent, so a misspelled member is rejected with a 400 instead of silently running the model's default program. On a response, records the program that served the request; absent when OpenAI applied standard safeguards implicitly.
  - cyber: string. Cyber trusted-access program. Use the value OpenAI lists for the model.. One of: standard, daybreak_blue, daybreak_red
- context_management: ContextManagement. Automatic context window management. The wire shape depends on the target provider: OpenAI-compatible providers accept an array of {type, compact_threshold} entries; Anthropic-compatible providers accept an object with an "edits" array (compact_20260112, clear_tool_uses_20250919, clear_thinking_20251015).
  - variant 1: array of object. OpenAI native shape — an array of context-management entries.
    - type: string. Entry type. Currently only "compaction" is supported.
    - compact_threshold: integer. Token threshold at which compaction should be triggered for this entry.
  - variant 2: object. Anthropic native shape — an object with an "edits" array.
    - edits: array of object
- instructions: string. System instructions for the model
- max_output_tokens: integer
- metadata: object
- parallel_tool_calls: boolean
- previous_response_id: string
- reasoning: object
  - effort: string. One of: none, minimal, low, medium, high, xhigh
  - generate_summary: string. One of: auto, concise, detailed
  - summary: string. One of: auto, concise, detailed
  - max_tokens: integer
- store: boolean
- temperature: number
- text: object
  - format: object
    - type: string. One of: text, json_object, json_schema
    - json_schema: object
      - name: string

## POST /pydanticai/v1/responses/input_tokens: request body (cont. 2)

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
