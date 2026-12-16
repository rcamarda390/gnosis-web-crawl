---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-25.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-27.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 9).

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 9)

- type: string. One of: response.ping, response.created, response.in_progress, response.completed, response.failed, response.incomplete, response.output_item.added, response.output_item.done, response.content_part.added, response.content_part.done, response.output_text.delta, response.output_text.done, response.refusal.delta, response.refusal.done, response.function_call_arguments.delta, response.function_call_arguments.done, response.file_search_call.in_progress, response.file_search_call.searching, response.file_search_call.results.added, response.file_search_call.results.completed, response.web_search_call.in_progress, response.web_search_call.searching, response.web_search_call.completed, response.web_search_call.results.added, response.web_search_call.results.completed, response.web_fetch_call.in_progress, response.web_fetch_call.fetching, response.web_fetch_call.completed, response.reasoning_summary_part.added, response.reasoning_summary_part.done, response.reasoning_summary_text.delta, response.reasoning_summary_text.done, response.image_generation_call.completed, response.image_generation_call.generating, response.image_generation_call.in_progress, response.image_generation_call.partial_image, response.mcp_call_arguments.delta, response.mcp_call_arguments.done, response.mcp_call.completed, response.mcp_call.failed (+15 more)
- sequence_number: integer
- response: ResponsesResponse
  - (fields of ResponsesResponse listed above)
- output_index: integer
- item: object
  - id: string
  - type: string. One of: message, file_search_call, computer_call, computer_call_output, web_search_call, web_fetch_call, function_call, function_call_output, code_interpreter_call, local_shell_call, local_shell_call_output, mcp_call, custom_tool_call, custom_tool_call_output, image_generation_call, mcp_list_tools, mcp_approval_request, mcp_approval_responses, reasoning, item_reference, refusal
  - status: string. One of: in_progress, completed, incomplete, interpreting, failed

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 10)

  - role: string. One of: assistant, user, system, developer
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
