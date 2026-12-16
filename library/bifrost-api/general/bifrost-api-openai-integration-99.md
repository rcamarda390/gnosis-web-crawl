---
title: "OpenAI Integration: POST /openai/v1/responses: responses (cont. 12)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/responses: responses (cont. 12)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-98.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-100.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/responses: responses (cont. 12).

## POST /openai/v1/responses: responses (cont. 12)

- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/responses/compact

Compact context (OpenAI)

Compresses a conversation into an opaque compaction item using the OpenAI-compatible
/v1/responses/compact endpoint. Drop-in compatible with the OpenAI SDK.

The response output contains the user messages plus a final item with
type: "response.compaction" and encrypted_content. Pass this output as input
to future Responses API calls to continue the conversation using the compacted context.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/responses/compact).

Operation ID: openaiCreateCompaction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/responses/compact: request body

Required: yes.

Content type: application/json. Schema: object

## POST /openai/v1/responses/compact: request body (cont. 1)

- model: string, required. Model identifier (e.g., "gpt-4o"). When routing through Bifrost's provider-prefixed path, use "provider/model" format.
- input: one of: string, array of object. Conversation to compact. Required unless previous_response_id is set. Compaction items (type "response.compaction") from prior responses may be included.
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

## POST /openai/v1/responses/compact: request body (cont. 2)

- fallbacks: array of string. Bifrost-specific — fallback model list in provider/model format.
