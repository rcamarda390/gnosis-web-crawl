---
title: "PydanticAI Integration: POST /pydanticai/v1/embeddings: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/embeddings: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-33.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-35.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/embeddings: responses (cont. 6).

## POST /pydanticai/v1/embeddings: responses (cont. 6)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /pydanticai/v1/models

List models (PydanticAI - OpenAI format)

Lists available models using OpenAI-compatible format via PydanticAI.

Operation ID: pydanticaiOpenAIListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /pydanticai/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: OpenAIListModelsResponse

- object: string. Default: "list"
- data: array of object
  - id: string. Model identifier
  - object: string. Default: "model"
  - owned_by: string
  - created: integer (int64)
  - active: boolean. GROQ-specific field
  - context_window: integer. GROQ-specific field

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /pydanticai/v1/responses

Create response (PydanticAI - OpenAI Responses API)

Creates a response using OpenAI Responses API format via PydanticAI.
Supports streaming via SSE.

Operation ID: pydanticaiOpenAIResponses. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /pydanticai/v1/responses: request body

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
