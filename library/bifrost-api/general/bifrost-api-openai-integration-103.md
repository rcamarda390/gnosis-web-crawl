---
title: "OpenAI Integration: POST /openai/v1/responses/input_tokens"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/responses/input_tokens."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-102.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-104.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/responses/input_tokens.

## POST /openai/v1/responses/input_tokens

Count input tokens

Counts the number of tokens in a Responses API request.

Operation ID: openaiCountInputTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/responses/input_tokens: request body

Required: yes.

Content type: application/json. Schema: OpenAIResponsesRequest

- model: string, required. Model identifier
- input: one of: string, array of object, required. Input - can be a string or array of messages
  - variant 2: array of object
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
- stream: boolean

## POST /openai/v1/responses/input_tokens: request body (cont. 1)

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
