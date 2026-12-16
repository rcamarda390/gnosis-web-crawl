---
title: "Cursor Integration: POST /cursor/model/{modelId}/invoke-with-response-stream"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cursor Integration: POST /cursor/model/{modelId}/invoke-with-response-stream."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-cursor-integration-4.md
---

# Cursor Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cursor-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cursor Integration: POST /cursor/model/{modelId}/invoke-with-response-stream.

## POST /cursor/model/{modelId}/invoke-with-response-stream

Bedrock invoke-with-response-stream (Cursor mount)

Operation ID: cursorBedrockInvokeStream. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/model/{modelId}/invoke-with-response-stream: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| modelId | path | yes | string |  |

### POST /cursor/model/{modelId}/invoke-with-response-stream: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/model/{modelId}/invoke-with-response-stream: responses

Response 200: AWS event stream of invoke chunks.

Content type: application/vnd.amazon.eventstream. Schema: string (binary)

## POST /cursor/rerank

Bedrock rerank (Cursor mount)

Operation ID: cursorBedrockRerank. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cursor/rerank: request body

Required: yes.

Content type: application/json. Schema: object

### POST /cursor/rerank: responses

Response 200: Successful response

Content type: application/json. Schema: object

## POST /cursor/v1/chat/completions

Cursor hybrid chat completions

Accepts Cursor's hybrid chat-completions payload (which is structurally
a Responses API request with input blocks) and returns a chat-
completions-shaped response (choices + delta chunks for streams).
Routes the request through the Responses pipeline internally.

Operation ID: cursorChatCompletions. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /cursor/v1/chat/completions: request body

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
