---
title: "Count Tokens"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#count-tokens
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Count Tokens."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-count-tokens-2.md
---

# Count Tokens

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#count-tokens · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Count Tokens.

Token counting utilities

Operations: 1.

## POST /v1/responses/input_tokens

Count tokens

Counts the number of tokens in the provided messages.

Operation ID: countTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/responses/input_tokens: request body

Required: yes.

Content type: application/json. Schema: CountTokensRequest

## POST /v1/responses/input_tokens: request body (cont. 1)

- model: string, required. Model in provider/model format
- messages: array of object, required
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
