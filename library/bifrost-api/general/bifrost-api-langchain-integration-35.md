---
title: "LangChain Integration: POST /langchain/v1/embeddings: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use LangChain Integration: POST /langchain/v1/embeddings: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-34.md
  - by-subject/bifrost-api/general/bifrost-api-langchain-integration-36.md
---

# LangChain Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#langchain-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LangChain Integration: POST /langchain/v1/embeddings: responses (cont. 6).

## POST /langchain/v1/embeddings: responses (cont. 6)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /langchain/v1/models

List models (LangChain - OpenAI format)

Lists available models using OpenAI-compatible format via LangChain.

Operation ID: langchainOpenAIListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /langchain/v1/models: responses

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

## POST /langchain/v1/responses

Create response (LangChain - OpenAI Responses API)

Creates a response using OpenAI Responses API format via LangChain.
Supports streaming via SSE.

Operation ID: langchainOpenAIResponses. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /langchain/v1/responses: request body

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
