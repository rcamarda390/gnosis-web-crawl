---
title: "Logging: GET /api/logs/sessions/{session_id}: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-66.md
  - by-subject/bifrost-api/general/bifrost-api-logging-68.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 8).

## GET /api/logs/sessions/{session_id}: responses (cont. 8)

  - responses_output: array of object
    - id: string
    - type: string. One of: message, file_search_call, computer_call, computer_call_output, web_search_call, web_fetch_call, function_call, function_call_output, code_interpreter_call, local_shell_call, local_shell_call_output, mcp_call, custom_tool_call, custom_tool_call_output, image_generation_call, mcp_list_tools, mcp_approval_request, mcp_approval_responses, reasoning, item_reference, refusal
    - status: string. One of: in_progress, completed, incomplete, interpreting, failed
    - role: string. One of: assistant, user, system, developer
    - content: one of: string, array of object
    - call_id: string
    - name: string
    - arguments: string
    - output: one of: string, array of object, object. Tool call output. A plain string for function/custom/local-shell tool outputs, an array of content blocks for structured function tool outputs, or a computer-tool screenshot object for computer_call_output.
      - variant 3: object. Computer tool call output (computer_screenshot).
    - async: boolean
    - action: object
    - error: one of: string, object
    - queries: array of string
    - results: array of object
    - summary: array of object
      - type: string, required. One of: summary_text
      - text: string, required
    - encrypted_content: string
  - embedding_output: array of array of number
  - params: object
  - tools: array of object
    - type: string, required. One of: function, custom
    - function: object
      - name: string, required
      - description: string
      - parameters: object
      - strict: boolean
    - custom: object
      - format: object
    - cache_control: CacheControl. Cache control settings for content blocks
      - type: string. One of: ephemeral
      - ttl: string. Time to live (e.g., "1m", "1h")
  - tool_calls: array of object
    - index: integer
    - type: string
    - id: string
    - function: object, required
      - name: string

## GET /api/logs/sessions/{session_id}: responses (cont. 9)

      - arguments: string
  - speech_input: object
  - transcription_input: object
  - image_generation_input: object
  - speech_output: object
  - transcription_output: object
  - image_generation_output: object
  - cache_debug: object
  - metadata: object. Custom metadata captured from request headers (configured via logging_headers or x-bf-lh-* prefix)
  - selected_key: object
  - virtual_key: object
  - is_passthrough: boolean. The request came through a passthrough route (/openai_passthrough, /anthropic_passthrough, /genai_passthrough, ...). Its object is the request type the route was inferred as (chat_completion, responses, embedding, ...), with the streaming variant for a streamed call (chat_completion_stream, responses_stream, text_completion_stream, ...), or passthrough / passthrough_stream when the route has no typed equivalent. Filtering objects=passthrough matches every passthrough row; objects=passthrough_stream matches the streamed ones.
  - passthrough_request_body: string. Raw passthrough request body (for passthrough integration routes)
  - passthrough_response_body: string. Raw passthrough response body (for passthrough integration routes)
  - routing_engine_logs: object. Detailed logs from the routing engine decision process
  - is_large_payload_request: boolean. Whether the request payload exceeded the large payload threshold
  - is_large_payload_response: boolean. Whether the response payload exceeded the large payload threshold
  - rerank_output: object. Rerank operation output
  - video_generation_input: object. Video generation request input
  - video_generation_output: object. Video generation response output
  - video_retrieve_output: object. Video retrieve response output
  - video_list_output: object. Video list response output
  - video_delete_output: object. Video delete response output
  - video_download_output: object. Video download response output
  - list_models_output: object. List models response output
