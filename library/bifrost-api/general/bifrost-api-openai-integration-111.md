---
title: "OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-110.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-112.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 8).

## GET /openai/v1/responses/{response_id}: responses (cont. 8)

      - rule_name: string
      - guardrail_name: string. Guardrail profile that matched
      - guardrail_provider: string. Guardrail provider type of the profile (for example regex or bedrock)
      - reason: string
      - assessments: array of string. Sanitized policy categories; never the matched text
      - action: string. What the guardrail did, or would have done when the rule only monitors. One of: detect, block, redact, transform
      - enforced: boolean. False when an output-monitor rule recorded the match without acting on it
  - parse_errors: array of object. Errors hit while parsing JSONL batch results
    - code: string
    - message: string
    - param: string
    - line: integer
  - converted_request_type: string
  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request
- search_results: array of PerplexitySearchResult
  - title: string
  - url: string
  - date: string
  - last_updated: string
  - snippet: string
  - source: string
- videos: array of PerplexityVideoResult
  - url: string
  - thumbnail_url: string
  - thumbnail_width: integer
  - thumbnail_height: integer
  - duration: number
- citations: array of string
Content type: text/event-stream. Schema: object
Streaming responses API response (SSE format)

## GET /openai/v1/responses/{response_id}: responses (cont. 9)

- type: string. One of: response.ping, response.created, response.in_progress, response.completed, response.failed, response.incomplete, response.output_item.added, response.output_item.done, response.content_part.added, response.content_part.done, response.output_text.delta, response.output_text.done, response.refusal.delta, response.refusal.done, response.function_call_arguments.delta, response.function_call_arguments.done, response.file_search_call.in_progress, response.file_search_call.searching, response.file_search_call.results.added, response.file_search_call.results.completed, response.web_search_call.in_progress, response.web_search_call.searching, response.web_search_call.completed, response.web_search_call.results.added, response.web_search_call.results.completed, response.web_fetch_call.in_progress, response.web_fetch_call.fetching, response.web_fetch_call.completed, response.reasoning_summary_part.added, response.reasoning_summary_part.done, response.reasoning_summary_text.delta, response.reasoning_summary_text.done, response.image_generation_call.completed, response.image_generation_call.generating, response.image_generation_call.in_progress, response.image_generation_call.partial_image, response.mcp_call_arguments.delta, response.mcp_call_arguments.done, response.mcp_call.completed, response.mcp_call.failed (+15 more)
- sequence_number: integer
- response: ResponsesResponse
  - (fields of ResponsesResponse listed above)
- output_index: integer
- item: object
  - id: string
  - type: string. One of: message, file_search_call, computer_call, computer_call_output, web_search_call, web_fetch_call, function_call, function_call_output, code_interpreter_call, local_shell_call, local_shell_call_output, mcp_call, custom_tool_call, custom_tool_call_output, image_generation_call, mcp_list_tools, mcp_approval_request, mcp_approval_responses, reasoning, item_reference, refusal
  - status: string. One of: in_progress, completed, incomplete, interpreting, failed
