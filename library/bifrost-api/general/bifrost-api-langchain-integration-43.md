---
title: "LangChain Integration: POST /langchain/v1/responses: responses (cont. 12)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use LangChain Integration: POST /langchain/v1/responses: responses (cont. 12)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-42.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-44.md
---

# LangChain Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LangChain Integration: POST /langchain/v1/responses: responses (cont. 12).

## POST /langchain/v1/responses: responses (cont. 12)

- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /langchain/v1/responses/input_tokens

Count input tokens (LangChain - OpenAI format)

Counts the number of tokens in a Responses API request via LangChain.

Operation ID: langchainOpenAICountInputTokens. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /langchain/v1/responses/input_tokens: request body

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
