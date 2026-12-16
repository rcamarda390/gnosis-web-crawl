---
title: "MCP: POST /v1/mcp/tool/execute: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /v1/mcp/tool/execute: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-57.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-59.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /v1/mcp/tool/execute: responses (cont. 1).

## POST /v1/mcp/tool/execute: responses (cont. 1)

- variant 1: ChatMessage
  - role: string, required. One of: assistant, user, system, tool, developer
  - name: string
  - content: one of: string, array of object. Message content - can be a string or array of content blocks
    - variant 2: array of object
      - type: string, required. One of: text, image_url, input_audio, file, refusal
      - text: string
      - refusal: string
      - image_url: object
      - input_audio: object
      - file: object
      - cache_control: CacheControl. Cache control settings for content blocks
  - tool_call_id: string. For tool messages
  - refusal: string
  - audio: object
    - id: string
    - data: string
    - expires_at: integer
    - transcript: string
  - reasoning: string
  - reasoning_details: array of object
    - id: string
    - index: integer
    - type: string. One of: reasoning.summary, reasoning.encrypted, reasoning.text
    - summary: string
    - text: string
    - signature: string
    - data: string
  - annotations: array of object
    - type: string
    - url_citation: object
      - start_index: integer
      - end_index: integer
      - title: string
      - url: string
      - sources: object
      - type: string
  - tool_calls: array of object
    - index: integer
    - type: string
    - id: string
    - function: object, required
      - name: string
      - arguments: string
- variant 2: object. Responses format response
  - id: string
  - type: string. One of: message, file_search_call, computer_call, computer_call_output, web_search_call, web_fetch_call, function_call, function_call_output, code_interpreter_call, local_shell_call, local_shell_call_output, mcp_call, custom_tool_call, custom_tool_call_output, image_generation_call, mcp_list_tools, mcp_approval_request, mcp_approval_responses, reasoning, item_reference, refusal
  - status: string. One of: in_progress, completed, incomplete, interpreting, failed
  - role: string. One of: assistant, user, system, developer

## POST /v1/mcp/tool/execute: responses (cont. 2)

  - content: one of: string, array of object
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

Example:
