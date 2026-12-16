---
title: "PydanticAI Integration: POST /pydanticai/v1/responses: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/responses: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-36.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-38.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/responses: responses (cont. 2).

## POST /pydanticai/v1/responses: responses (cont. 2)

      - annotations: array of object
      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
  - call_id: string
  - name: string
  - arguments: string
  - output: one of: string, array of object, object. Tool call output. A plain string for function/custom/local-shell tool outputs, an array of content blocks for structured function tool outputs, or a computer-tool screenshot object for computer_call_output.
    - variant 2: array of object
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
      - annotations: array of object
      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
    - variant 3: object. Computer tool call output (computer_screenshot).
      - type: string. One of: computer_screenshot
      - file_id: string
      - image_url: string
  - async: boolean
  - action: object
  - error: one of: string, object
  - queries: array of string
  - results: array of object
  - summary: array of object
    - type: string, required. One of: summary_text
    - text: string, required
  - encrypted_content: string
- parallel_tool_calls: boolean
- previous_response_id: string
- prompt: object
- prompt_cache_key: string
- reasoning: object
  - effort: string. One of: none, minimal, low, medium, high, xhigh
  - generate_summary: string. Deprecated
  - summary: string. One of: auto, concise, detailed
  - max_tokens: integer
- safety_identifier: string
- service_tier: string
- status: string. One of: completed, failed, in_progress, canceled, queued, incomplete
- stop_reason: string

## POST /pydanticai/v1/responses: responses (cont. 3)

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
