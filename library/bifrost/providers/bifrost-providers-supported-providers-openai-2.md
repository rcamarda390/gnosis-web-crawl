---
title: "OpenAI: 1. Chat Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: 1. Chat Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-3.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: 1. Chat Completions.

## 1. Chat Completions

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| messages | [array](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L15) | ✅ | [ChatMessage](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L370) array with roles ([docs](https://platform.openai.com/docs/api-reference/chat/create#chat-create-messages)) |
| temperature | float | ❌ | Sampling temperature (0-2) |
| top_p | float | ❌ | Nucleus sampling parameter |
| stop | string/array | ❌ | Stop sequences |
| max_completion_tokens | int | ❌ | Min 16, max output tokens |
| frequency_penalty | float | ❌ | Frequency penalty (-2 to 2) |
| presence_penalty | float | ❌ | Presence penalty (-2 to 2) |
| logit_bias | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L25) | ❌ | Token logit adjustments |
| logprobs | bool | ❌ | Include log probabilities |
| top_logprobs | int | ❌ | Number of log probabilities per token |
| seed | int | ❌ | Reproducibility seed |
| response_format | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L23) | ❌ | Output format ([docs](https://platform.openai.com/docs/api-reference/chat/create#chat-create-response_format)) |
| tools | [array](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L21) | ❌ | [Tool](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L600) objects ([docs](https://platform.openai.com/docs/api-reference/chat/create#chat-create-tools)) |
| tool_choice | string/[object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L22) | ❌ | "auto", "none", "required", or specific tool |
| parallel_tool_calls | bool | ❌ | Allow multiple simultaneous tool calls |

## 1. Chat Completions (cont. 1)

| Parameter | Type | Required | Notes |
| - | - | - | - |
| stream_options | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L26) | ❌ | Streaming options ([docs](https://platform.openai.com/docs/api-reference/chat/create#chat-create-stream_options)) |
| reasoning | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L24) | ❌ | Reasoning parameters ([Bifrost docs](by-subject/bifrost/providers/bifrost-providers-reasoning.md), [OpenAI docs](https://platform.openai.com/docs/api-reference/chat/create#chat-create-reasoning)) |
| user | string | ❌ | Truncated to 64 chars |
| metadata | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L27) | ❌ | Custom metadata |
| store | bool | ❌ | Filtered for non-OpenAI routing |
| service_tier | string | ❌ | Filtered for non-OpenAI routing |
| prompt_cache_key | string | ❌ | Filtered for non-OpenAI routing |
| prediction | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L28) | ❌ | Predicted output for acceleration |
| audio | [object](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L29) | ❌ | Audio output config |
| modalities | [array](https://github.com/maximhq/bifrost/blob/main/core/schemas/chatcompletions.go#L30) | ❌ | Response modalities (text, audio) |
