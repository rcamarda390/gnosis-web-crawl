---
title: "Compatibility Plugin: 2. Chat-to-Responses Conversion"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Compatibility Plugin: 2. Chat-to-Responses Conversion."
relates_to:
  - by-subject/bifrost/features/bifrost-features-compat-plugin.md
  - by-subject/bifrost/features/bifrost-features-compat-plugin-3.md
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Compatibility Plugin: 2. Chat-to-Responses Conversion.

## 2. Chat-to-Responses Conversion

Some AI models (like OpenAI o1-pro) only support the responses API and don't support native chat completion endpoints. LiteLLM compatibility mode automatically handles this by:

1. Checking if the model supports chat completion natively (using the model catalog)
2. If not supported, converting your chat message to responses API format
3. Calling the responses endpoint internally
4. Transforming the response back to chat completion format

> [!NOTE]
>
> Smart Conversion: The conversion only happens when the model doesn't support chat completions natively. If a model has native chat completion support (like OpenAI's gpt-4 models), Bifrost uses the chat completion endpoint directly without any conversion.

This allows you to use a unified chat completion interface across all providers, even those that only support responses API.

## How It Works

When LiteLLM compatibility is enabled and you make a chat completion request, Bifrost first checks if the model supports chat completion:

```mermaid theme={null}
flowchart LR
A[Chat Completion Request] --> B{Model Supports Chat Completion?}
B -->|Yes| C[Call Chat Completion API]
B -->|No| D[Convert to Responses Message]
D --> E[Call Responses API]
E --> F[Transform Response]
C --> G[Chat Completion Response]
F --> G
```

## 3. Reasoning-Only Models to Responses

Some models (for example several GPT-5 series models) do not support reasoning together with tool calls on the chat completions API. Their datasheet entry sets supports_reasoning_with_tool_calls: false. For any chat completion request on such a model, with or without tools, Bifrost:

1. Calls the Responses API instead, where reasoning and tools work together
2. Transforms the response back to chat completion format

With force_reasoning_only_models_to_responses off, the request stays on chat completions. What happens to reasoning then depends on should_drop_params:

* should_drop_params on: when the request carries tools, reasoning is turned off (dropped, or set to none when the model supports it).
* should_drop_params off: the request is sent with its reasoning setting unchanged.

Controlled by force_reasoning_only_models_to_responses (on by default).
