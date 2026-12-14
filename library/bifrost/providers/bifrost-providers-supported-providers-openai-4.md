---
title: "OpenAI: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-5.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: 2. Responses API.

## 2. Responses API

The Responses API is OpenAI's structured output API.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| input | string/[array](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L40) | ✅ | Text or [ContentBlock](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L500) array ([docs](https://platform.openai.com/docs/api-reference/responses/create#responses-create-input)) |
| max_output_tokens | int | ✅ | Maximum output length |
| access_programs | object | ❌ | Trusted-access program selection, {"cyber": "standard" \| "daybreak_blue" \| "daybreak_red"}. OpenAI only; see Trusted access |
| background | bool | ❌ | Run request in background mode |
| conversation | string | ❌ | Conversation ID for continuing a conversation |
| include | array | ❌ | Array of fields to include in response (e.g., "web_search_call.action.sources") |
| instructions | string | ❌ | System instructions |
| max_tool_calls | int | ❌ | Maximum number of tool calls |
| metadata | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L94) | ❌ | Custom metadata |
| parallel_tool_calls | bool | ❌ | Allow multiple simultaneous tool calls |
| previous_response_id | string | ❌ | ID of previous response to continue from |
| prompt_cache_key | string | ❌ | Prompt caching key |
| reasoning | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L238) | ❌ | [ResponsesParametersReasoning](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L238) configuration ([Bifrost docs](by-subject/bifrost/providers/bifrost-providers-reasoning.md)) |
| safety_identifier | string | ❌ | Safety identifier for content filtering |
| service_tier | string | ❌ | Service tier for the request |

## 2. Responses API (cont. 1)

| Parameter | Type | Required | Notes |
| - | - | - | - |
| stream_options | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L116) | ❌ | [ResponsesStreamOptions](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L116) configuration |
| store | bool | ❌ | Store the response for later retrieval |
| temperature | float | ❌ | Sampling temperature |
| text | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L120) | ❌ | [ResponsesTextConfig](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L120) for output formatting |
| top_logprobs | int | ❌ | Number of log probabilities to return per token |
| top_p | float | ❌ | Nucleus sampling parameter |
| tool_choice | string/[object](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L969) | ❌ | [ResponsesToolChoice](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L969) strategy |
| tools | [array](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L1050) | ❌ | [ResponsesTool](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L1050) objects ([docs](https://platform.openai.com/docs/api-reference/responses/create#responses-create-tools)) |
| truncation | string | ❌ | Truncation strategy (auto or off) |
| user | string | ❌ | Truncated to 64 chars |

Special Message Handling (gpt-oss vs other models):

OpenAI models handle reasoning differently depending on the model family:

* Non-gpt-oss models (GPT-4o, o1, etc.): Send reasoning as summaries. Reasoning-only messages (with no summary and only content blocks) are filtered out since these models don't support reasoning content blocks in the request format.
* gpt-oss models: Send reasoning as content blocks. Reasoning summaries in the request are converted to content blocks since gpt-oss expects reasoning as structured blocks, not summaries.
