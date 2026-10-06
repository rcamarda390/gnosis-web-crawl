---
title: "OpenAI: 1. Chat Completions (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: 1. Chat Completions (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-2", "bifrost-providers-supported-providers-openai-4"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: 1. Chat Completions (cont. 2).

## 1. Chat Completions (cont. 2)

* **Reasoning:** OpenAI supports `reasoning.effort` (`minimal`, `low`, `medium`, `high`) and `reasoning.max_tokens` - both passed through directly. When routing to other providers, `"minimal"` effort is converted to `"low"` for compatibility. See [Bifrost reasoning docs](/providers/reasoning).
* **Messages:** All message roles are supported: `system`, `user`, `assistant`, `tool`, `developer` (treated as system). Content types: text, images via URL (`image_url`), audio input (`input_audio`). Tool messages include a `tool_call_id`.
* **Tools:** Standard OpenAI tool format with strict mode support. Tool choice: `"auto"`, `"none"`, `"required"`, or specific tool by name.
* **Responses:** Passed through in standard OpenAI format. Finish reasons: `stop`, `length`, `tool_calls`, `content_filter`. Usage includes token counts and optionally cached/reasoning token details.
* **Streaming:** Server-Sent Events format with `delta.content`, `delta.tool_calls`, `finish_reason`, and `usage` (final chunk only, automatically included by Bifrost). `stream_options: { include_usage: true }` is set by default for all streaming calls.
* **Cache Control:** `cache_control` fields are stripped from messages, their content blocks, and tools before sending. The exception is the **gpt-5.6 family**, where a marked text block is translated into OpenAI's own `prompt_cache_breakpoint` and the request is switched to `prompt_cache_options.mode: "explicit"`. Those models default to implicit caching, which anchors the cached prefix to the newest message and bills a cache write every turn; explicit mode pins it. Earlier models have no such field, so stripping remains correct for them. Bifrost can also add the marker for clients that send none - see [Prompt caching](/features/prompt-caching).
* **Token Enforcement:** `max_completion_tokens` is enforced to have a minimum of 16. Values below 16 are automatically set to 16.

## 1. Chat Completions (cont. 3)

* **Special handling:** `user` field is truncated to 64 characters; `prompt_cache_key`, `store`, `service_tier` are filtered when routing to non-OpenAI providers

***

## 2. Responses API

The Responses API is OpenAI's structured output API.

**Request Parameters**
