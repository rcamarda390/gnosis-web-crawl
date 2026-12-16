---
title: "Responses: GET /v1/responses/{response_id}: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Responses: GET /v1/responses/{response_id}: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-responses.md
  - by-subject/bifrost-api/general/bifrost-api-responses-9.md
  - by-subject/bifrost-api/general/bifrost-api-responses-11.md
---

# Responses

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Responses: GET /v1/responses/{response_id}: parameters.

## GET /v1/responses/{response_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| response_id | path | yes | string | The ID of the response to retrieve |
| provider | query | no | ModelProvider | Provider the response was created with (defaults to openai) One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
| include | query | no | array of string | Additional fields to include (repeatable) |
| starting_after | query | no | integer | Sequence number of the event after which to start the response |
| include_obfuscation | query | no | boolean | Whether to include obfuscation on the response |
| stream | query | no | boolean | When true, replays the stored response as SSE events instead of a single JSON object |

## GET /v1/responses/{response_id}: responses

Response 200: Successful response

Content type: application/json. Schema: ResponsesResponse

## GET /v1/responses/{response_id}: responses (cont. 1)

- id: string
- access_programs: AccessPrograms. OpenAI trusted-access programs (Daybreak). On a request, selects the program the request runs under; it is forwarded only to OpenAI and dropped for every other provider. Members other than cyber, and a cyber that is not one of the listed values, are forwarded to OpenAI as sent, so a misspelled member is rejected with a 400 instead of silently running the model's default program. On a response, records the program that served the request; absent when OpenAI applied standard safeguards implicitly.
  - cyber: string. Cyber trusted-access program. Use the value OpenAI lists for the model.. One of: standard, daybreak_blue, daybreak_red
- background: boolean
- conversation: object
- created_at: integer
- error: object
  - code: string, required
  - message: string, required
- include: array of string
- incomplete_details: object
  - reason: string, required
- instructions: object
- max_output_tokens: integer
- max_tool_calls: integer
- metadata: object
- model: string
- output: array of object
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
