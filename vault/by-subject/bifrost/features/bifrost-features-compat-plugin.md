---
title: "Compatibility Plugin"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Compatibility Plugin."
relates_to: ["bifrost-features-compat-plugin-2"]
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Compatibility Plugin.

> Request and response transformations for LiteLLM proxy/SDK compatibility.

## Compatibility Transformations

The LiteLLM compatibility plugin provides two transformations:

1. **Text-to-Chat Conversion** - Automatically converts text completion requests to chat completion format for models that only support chat APIs
2. **Chat-to-Responses Conversion** - Automatically converts chat completion requests to responses format for models that only support responses APIs
3. **Drop Unsupported Params** - Automatically drops unsupported parameters if the model doesn't support them
4. **Unsupported Parameter Conversion** - Automatically converts unsupported parameters to their supported equivalents

When either transformation is applied, responses include `extra_fields.converted_request_type: <transformed_request_type>`. If request parameters are dropped, the keys are added in `extra_fields.dropped_compat_plugin_params`.

***

## 1. Text-to-Chat Conversion

Many modern AI models (like GPT-3.5-turbo, GPT-4, Claude, etc.) only support the chat completion API and don't have native text completion endpoints. LiteLLM compatibility mode automatically handles this by:

1. Checking if the model supports text completion natively (using the model catalog)
2. If not supported, converting your text prompt to chat message format
3. Calling the chat completion endpoint internally
4. Transforming the response back to text completion format
5. Returning content in `choices[0].text` instead of `choices[0].message.content`

<Note>
  **Smart Conversion**: The conversion only happens when the model doesn't support text completions natively. If a model has native text completion support (like OpenAI's davinci models), Bifrost uses the text completion endpoint directly without any conversion.
</Note>

This allows you to use a unified text completion interface across all providers, even those that only support chat completions.

## How It Works

When LiteLLM compatibility is enabled and you make a text completion request, Bifrost first checks if the model supports text completion:

```mermaid theme={null}
flowchart LR
A[Text Completion Request] --> B{Model Supports Text Completion?}
B -->|Yes| C[Call Text Completion API]
B -->|No| D[Convert to Chat Message]
D --> E[Call Chat Completion API]
E --> F[Transform Response]
C --> G[Text Completion Response]
F --> G
```

**Request Transformation:**

* Your text prompt becomes a user message: `{"role": "user", "content": "your prompt"}`
* Parameters like `max_tokens`, `temperature`, `top_p` are mapped to chat equivalents
* Fallbacks are preserved

**Response Transformation:**

* `choices[0].message.content` → `choices[0].text`
* `object: "chat.completion"` → `object: "text_completion"`
* Usage statistics and metadata are preserved

## 2. Chat-to-Responses Conversion

Some AI models (like OpenAI o1-pro) only support the responses API and don't support native chat completion endpoints. LiteLLM compatibility mode automatically handles this by:

1. Checking if the model supports chat completion natively (using the model catalog)
2. If not supported, converting your chat message to responses API format
3. Calling the responses endpoint internally
4. Transforming the response back to chat completion format

<Note>
  **Smart Conversion**: The conversion only happens when the model doesn't support chat completions natively. If a model has native chat completion support (like OpenAI's gpt-4 models), Bifrost uses the chat completion endpoint directly without any conversion.
</Note>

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
