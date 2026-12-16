---
title: "Responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-responses-2.md
---

# Responses

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Responses.

OpenAI Responses API compatible endpoints

Operations: 6.

## GET /v1/responses

Responses API over WebSocket

Upgrades the connection to a WebSocket and runs the OpenAI Responses API
in WebSocket Mode. Clients send response.create events on the socket and
receive streamed events through the standard inference pipeline (PreLLMHook,
key selection, provider call, PostLLMHook).

Auth is identical to the HTTP POST variant — Bearer/Basic/Virtual Key/API Key
may be supplied as request headers on the upgrade request. The OpenAI SDK can
also pass an API key via the openai-insecure-api-key.<key> WebSocket
subprotocol.

This GET endpoint shares its path with the POST inference endpoint; route
selection is based on the Upgrade: websocket request header.

Operation ID: createResponseWebSocket. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /v1/responses: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| Upgrade | header | yes | string | Must be websocket One of: websocket |
| Sec-WebSocket-Protocol | header | no | string | Optional WebSocket subprotocol. Use openai-insecure-api-key.<key> to authenticate when headers cannot be supplied by the client. |

### GET /v1/responses: responses

Response 101: Switching Protocols — WebSocket upgrade succeeded

Response 401: Authentication failed

Response 429: Maximum concurrent WebSocket connections reached

## POST /v1/responses

Create a response

Creates a response using the OpenAI Responses API format. Supports streaming via SSE.

Operation ID: createResponse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/responses: request body

Required: yes.

Content type: application/json. Schema: ResponsesRequest

- model: string, required. Model in provider/model format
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
- fallbacks: array of string
- stream: boolean
