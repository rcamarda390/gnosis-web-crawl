---
title: "OpenAI Integration: POST /openai/v1/responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-90.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-92.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/responses.

## POST /openai/v1/responses

Create response (OpenAI Responses API)

Creates a response using OpenAI Responses API format.
Supports streaming via SSE.

Async inference: Send x-bf-async: true to submit the request as a background job and receive a job ID immediately. Poll with x-bf-async-id: <job-id> to retrieve the result. When the job is still processing, the response status will not be completed. When completed, the full response with output_text will be returned. See [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) for details.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/responses).

Operation ID: openaiCreateResponse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/responses: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async | header | no | string | Set to true to submit this request as an async job. Returns immediately with a job ID. Not compatible with streaming. One of: true |
| x-bf-async-id | header | no | string | Poll for results of a previously submitted async job by providing the job ID returned from the initial async request. |
| x-bf-async-job-result-ttl | header | no | integer | Override the default result TTL in seconds. Results expire after this duration from completion time. Default: 3600 |

## POST /openai/v1/responses: request body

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
