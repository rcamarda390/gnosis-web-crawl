---
title: "Responses: GET /v1/responses/{response_id}/input_items: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Responses: GET /v1/responses/{response_id}/input_items: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-responses.md
  - by-subject/bifrost-api/general/bifrost-api-responses-22.md
  - by-subject/bifrost-api/general/bifrost-api-responses-24.md
---

# Responses

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#responses · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Responses: GET /v1/responses/{response_id}/input_items: parameters.

## GET /v1/responses/{response_id}/input_items: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| response_id | path | yes | string | The ID of the response |
| provider | query | no | ModelProvider | Provider the response was created with (defaults to openai) One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
| after | query | no | string | Cursor for pagination (item ID to list items after) |
| include | query | no | array of string | Additional fields to include (repeatable) |
| limit | query | no | integer | Maximum number of input items to return |
| order | query | no | string | Sort order One of: asc, desc |

## GET /v1/responses/{response_id}/input_items: responses

Response 200: Successful response

Content type: application/json. Schema: BifrostResponsesInputItemsResponse
List payload for a response's input items.

## GET /v1/responses/{response_id}/input_items: responses (cont. 1)

- object: string
- data: array of object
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
      - filename: string
      - file_type: string
      - input_audio: object
      - annotations: array of object
      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
  - call_id: string
  - name: string
  - arguments: string
  - output: one of: string, array of object, object. Tool call output. A plain string for function/custom/local-shell tool outputs, an array of content blocks for structured function tool outputs, or a computer-tool screenshot object for computer_call_output.
    - variant 2: array of object
      - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
      - file_id: string
      - text: string
      - signature: string
      - image_url: string
      - detail: string
      - file_data: string
      - file_url: string
      - filename: string
      - file_type: string
      - input_audio: object
      - annotations: array of object
