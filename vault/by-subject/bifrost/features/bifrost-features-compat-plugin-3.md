---
title: "Compatibility Plugin: Transformations Reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Compatibility Plugin: Transformations Reference."
relates_to: ["bifrost-features-compat-plugin", "bifrost-features-compat-plugin-2"]
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Compatibility Plugin: Transformations Reference.

## Transformations Reference

### Transformation 1: Text-to-Chat Conversion

**Applies to:** Text completion requests on chat-only models

| Phase | Original | Transformed |
| - | - | - |
| Request | Text prompt (string) | Chat message with `role: "user"` |
| Request | Array prompts | Concatenated into text content blocks |
| Request | `text_completion` request type | `chat_completion` request type |
| Request | `max_tokens`, `temperature`, `top_p` | Mapped to chat equivalents |
| Response | `choices[0].message.content` | `choices[0].text` |
| Response | `object: "chat.completion"` | `object: "text_completion"` |

### Transformation 2: Chat-to-Responses Conversion

**Applies to:** Chat completion requests on responses-only models

| Phase | Original | Transformed |
| - | - | - |
| Request | Chat message with `role: "user"` | Responses input with `role: "user"` |
| Request | `chat_completion` request type | `responses` request type |

### Metadata Set on Transformed Responses

When either transformation is applied:

* `extra_fields.request_type`: Reflects the original request type
* `extra_fields.original_model_requested`: The originally requested model
* `extra_fields.resolved_model_used`: The actual provider API identifier used (equals original\_model\_requested when no alias mapping exists)

### Error Handling

When errors occur on transformed requests:

* Original request type and model are preserved in error metadata
* `extra_fields.converted_request_type`: Set to type of request that was converted to (i.e., `chat_completion` or `responses`)
* `extra_fields.provider`: The provider that handled the request
* `extra_fields.original_model_requested`: The originally requested model
* `extra_fields.dropped_compat_plugin_params`: If any unsupported parameters were dropped, the keys are added here

## Header Overrides

To enable compat plugins per request, you can use `x-bf-compat` header:

* When `x-bf-compat: true` or `x-bf-compat: ["*"]`, enables all compat plugins options
* When `x-bf-compat: ["<setting1>","<setting2>"]`, enables the specified settings (available settings: `convert_text_to_chat`, `convert_chat_to_responses`, `should_drop_params`, `should_convert_params`, `azure_deepseek`)

## What's Preserved

* Model selection and fallback chain
* Temperature, top\_p, max\_tokens, and other generation parameters
* Stop sequences and frequency/presence penalties
* Usage statistics and token counts

## When to Use This

**Good Use Cases:**

* Migrating from LiteLLM to Bifrost without code changes
* Maintaining backward compatibility with text completion interfaces or chat completion interfaces
* Using a unified API across providers with different capabilities

**Consider Alternatives When:**

* You need chat-specific features (system messages, conversation history)
* You want explicit control over message formatting
* Performance is critical (direct chat requests avoid conversion overhead)

## Related Features

* [Fallbacks](/features/fallbacks) - Automatic provider failover
* [Drop-in Replacement](/features/drop-in-replacement) - Use existing SDKs with Bifrost
* [LiteLLM Integration](/integrations/litellm-sdk) - Using LiteLLM SDK with Bifrost

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
