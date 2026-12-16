---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-21.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-23.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 1).

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 1)

- id: string
- access_programs: AccessPrograms. OpenAI trusted-access programs (Daybreak). On a request, selects the program the request runs under; it is forwarded only to OpenAI and dropped for every other provider. Members other than cyber, and a cyber that is not one of the listed values, are forwarded to OpenAI as sent, so a misspelled member is rejected with a 400 instead of silently running the model's default program. On a response, records the program that served the request; absent when OpenAI applied standard safeguards implicitly.
  - (fields of AccessPrograms listed above)
- background: boolean
- conversation: object
- created_at: integer
- error: object
  - code: string, required
  - message: string, required
- include: array of string
- incomplete_details: object
  - reason: string, required
- instructions: object
- max_output_tokens: integer
- max_tool_calls: integer
- metadata: object
- model: string
- output: array of object
  - id: string
  - type: string. One of: message, file_search_call, computer_call, computer_call_output, web_search_call, web_fetch_call, function_call, function_call_output, code_interpreter_call, local_shell_call, local_shell_call_output, mcp_call, custom_tool_call, custom_tool_call_output, image_generation_call, mcp_list_tools, mcp_approval_request, mcp_approval_responses, reasoning, item_reference, refusal
  - status: string. One of: in_progress, completed, incomplete, interpreting, failed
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

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 2)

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
