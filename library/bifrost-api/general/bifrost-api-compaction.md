---
title: "Compaction"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#compaction
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Compaction."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-compaction-2.md
---

# Compaction

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#compaction · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Compaction.

Operations: 1.

## POST /v1/responses/compact

Compact context

Compresses a conversation into an opaque encrypted compaction item using the
OpenAI-compatible context compaction API.

The response output array contains the original user messages plus a final item
with type: "response.compaction" and an encrypted_content field. Pass the
full output array as input to future Responses API requests to continue the
conversation without retransmitting the full history.

Supported providers: OpenAI, Azure OpenAI, xAI. Requests to unsupported
providers return a 400 error.

Operation ID: createCompaction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/responses/compact: request body

Required: yes.

Content type: application/json. Schema: object

## POST /v1/responses/compact: request body (cont. 1)

- model: string, required. Model in provider/model format (e.g., "openai/gpt-4o")
- input: one of: string, array of object. Conversation to compact. Required unless previous_response_id is provided. Can be a string or array of ResponsesMessage objects. Compaction items from prior responses (type "response.compaction") may be included in the array.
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
- instructions: string. System instructions that persist across the compacted context.
- previous_response_id: string. ID of a previous response to extend rather than sending full input.
- prompt_cache_key: string
- prompt_cache_retention: string
- service_tier: string

## POST /v1/responses/compact: request body (cont. 2)

- fallbacks: array of string. Fallback model list in provider/model format.
