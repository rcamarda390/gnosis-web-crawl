---
title: "OpenAI: 2. Responses API (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: 2. Responses API (cont. 3)."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-4", "bifrost-providers-supported-providers-openai-6"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: 2. Responses API (cont. 3).

## 2. Responses API (cont. 3)

* `max_output_tokens` is enforced to have a minimum of 16. Values below 16 are automatically set to 16.
* `reasoning.max_tokens` field is automatically removed from JSON output (OpenAI Responses API doesn't accept it).

**Other conversions:**

* Action types `zoom` and `region` are converted to `screenshot`
* `cache_control` fields are stripped from messages and tools
* Unsupported tool types are silently filtered (only these are supported: `function`, `file_search`, `computer_use_preview`, `web_search`, `mcp`, `code_interpreter`, `image_generation`, `local_shell`, `custom`, `web_search_preview`)

**Response:** Includes `id`, `status` (`completed`, `incomplete`, `pending`, `error`), `output` array with message content, and token `usage`.

**Streaming:** Server-Sent Events. `stream_options: { include_usage: true }` is set by default for all streaming calls. Each event carries a `type` field ([`ResponsesStreamResponseType`](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L3039)) with one of the following values:

## 2. Responses API (cont. 4)

| Category | Event Types |
| - | - |
| Response lifecycle | `response.created`, `response.queued`, `response.in_progress`, `response.completed`, `response.failed`, `response.incomplete` |
| Output items & content | `response.output_item.added`, `response.output_item.done`, `response.content_part.added`, `response.content_part.done`, `response.output_text.delta`, `response.output_text.done` |
| Refusals & annotations | `response.refusal.delta`, `response.refusal.done`, `response.output_text.annotation.added`, `response.output_text.annotation.done` |
| Function & custom tool calls | `response.function_call_arguments.delta`, `response.function_call_arguments.done`, `response.custom_tool_call_input.delta`, `response.custom_tool_call_input.done` |
| File search | `response.file_search_call.in_progress`, `response.file_search_call.searching`, `response.file_search_call.results.added`, `response.file_search_call.results.completed` |
| Web search | `response.web_search_call.in_progress`, `response.web_search_call.searching`, `response.web_search_call.completed`, `response.web_search_call.results.added`, `response.web_search_call.results.completed` |
| Web fetch | `response.web_fetch_call.in_progress`, `response.web_fetch_call.fetching`, `response.web_fetch_call.completed` |
| Reasoning summaries | `response.reasoning_summary_part.added`, `response.reasoning_summary_part.done`, `response.reasoning_summary_text.delta`, `response.reasoning_summary_text.done` |
| Image generation | `response.image_generation_call.in_progress`, `response.image_generation_call.generating`, `response.image_generation_call.partial_image`, `response.image_generation_call.completed` |
| MCP | `response.mcp_call_arguments.delta`, `response.mcp_call_arguments.done`, `response.mcp_call.in_progress`, `response.mcp_call.completed`, `response.mcp_call.failed`, `response.mcp_list_tools.in_progress`, `response.mcp_list_tools.completed`, `response.mcp_list_tools.failed` |

## 2. Responses API (cont. 5)

| Category | Event Types |
| - | - |
| Code interpreter | `response.code_interpreter_call.in_progress`, `response.code_interpreter_call.interpreting`, `response.code_interpreter_call.completed`, `response.code_interpreter_call_code.delta`, `response.code_interpreter_call_code.done` |
| Keepalive & errors | `response.ping` (sent by few providers, e.g. Anthropic), `error` |

## Response Lifecycle

Manage stored and background responses after creation (requests made with `store: true` or `background: true`). All lifecycle operations accept an optional `provider` query parameter (defaults to `openai`); providers that do not implement these operations return an unsupported operation error.

<Note>
  When multiple API keys are configured for the provider, pin key selection on lifecycle calls (for example, with the `x-bf-api-key-id` header, see [Request Options](/providers/request-options)) so they hit the same upstream account as the create call that produced the `response_id`.
</Note>
