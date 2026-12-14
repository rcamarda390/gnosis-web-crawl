---
title: "OpenAI: Trusted access (Daybreak) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: Trusted access (Daybreak) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-7.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: Trusted access (Daybreak) (cont. 1).

## Trusted access (Daybreak) (cont. 1)

| Category | Event Types |
| - | - |
| Response lifecycle | response.created, response.queued, response.in_progress, response.completed, response.failed, response.incomplete |
| Output items & content | response.output_item.added, response.output_item.done, response.content_part.added, response.content_part.done, response.output_text.delta, response.output_text.done |
| Refusals & annotations | response.refusal.delta, response.refusal.done, response.output_text.annotation.added, response.output_text.annotation.done |
| Function & custom tool calls | response.function_call_arguments.delta, response.function_call_arguments.done, response.custom_tool_call_input.delta, response.custom_tool_call_input.done |
| File search | response.file_search_call.in_progress, response.file_search_call.searching, response.file_search_call.results.added, response.file_search_call.results.completed |
| Web search | response.web_search_call.in_progress, response.web_search_call.searching, response.web_search_call.completed, response.web_search_call.results.added, response.web_search_call.results.completed |
| Web fetch | response.web_fetch_call.in_progress, response.web_fetch_call.fetching, response.web_fetch_call.completed |
| Reasoning summaries | response.reasoning_summary_part.added, response.reasoning_summary_part.done, response.reasoning_summary_text.delta, response.reasoning_summary_text.done |
| Image generation | response.image_generation_call.in_progress, response.image_generation_call.generating, response.image_generation_call.partial_image, response.image_generation_call.completed |
| MCP | response.mcp_call_arguments.delta, response.mcp_call_arguments.done, response.mcp_call.in_progress, response.mcp_call.completed, response.mcp_call.failed, response.mcp_list_tools.in_progress, response.mcp_list_tools.completed, response.mcp_list_tools.failed |

## Trusted access (Daybreak) (cont. 2)

| Category | Event Types |
| - | - |
| Code interpreter | response.code_interpreter_call.in_progress, response.code_interpreter_call.interpreting, response.code_interpreter_call.completed, response.code_interpreter_call_code.delta, response.code_interpreter_call_code.done |
| Shell | response.shell_call_command.added, response.shell_call_command.delta, response.shell_call_command.done, response.shell_call_output_content.delta, response.shell_call_output_content.done |
| Keepalive & errors | response.ping (sent by few providers, e.g. Anthropic), error |

## Response Lifecycle

Manage stored and background responses after creation (requests made with store: true or background: true). All lifecycle operations accept an optional provider query parameter (defaults to openai); providers that do not implement these operations return an unsupported operation error.

> [!NOTE]
>
> When multiple API keys are configured for the provider, pin key selection on lifecycle calls (for example, with the x-bf-api-key-id header, see [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md)) so they hit the same upstream account as the create call that produced the response_id.

## Retrieve Response

GET /v1/responses/{response_id} - Retrieve a stored response ([docs](https://platform.openai.com/docs/api-reference/responses/get))

Query Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| include | array | ❌ | Additional fields to include (repeat the parameter for multiple values) |
| starting_after | int | ❌ | Sequence number of the event after which to start the response |
| include_obfuscation | bool | ❌ | Whether to include obfuscation on the response |
| stream | bool | ❌ | When true, replays the stored response as SSE events |

Response: The full response object, same shape as POST /v1/responses. With stream=true, the same SSE event stream as POST /v1/responses with stream: true.

## Delete Response

DELETE /v1/responses/{response_id} - Delete a stored response ([docs](https://platform.openai.com/docs/api-reference/responses/delete))

Response: [BifrostResponsesDeleteResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L126) with id, object, and deleted: true.
