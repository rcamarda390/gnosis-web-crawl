---
title: "Compatibility Plugin: Enabling LiteLLM Compatibility"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Compatibility Plugin: Enabling LiteLLM Compatibility."
relates_to:
  - by-subject/bifrost/features/bifrost-features-compat-plugin.md
  - by-subject/bifrost/features/bifrost-features-compat-plugin-3.md
  - by-subject/bifrost/features/bifrost-features-compat-plugin-5.md
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Compatibility Plugin: Enabling LiteLLM Compatibility.

## Enabling LiteLLM Compatibility

> [tab] Gateway UI
>
> 1. Open the Bifrost dashboard
> 2. Navigate to Settings → Compatibility
> 3. There you can enable the features you need:
>    * Convert Text to Chat - converts text completion requests to chat for models that only support chat
>    * Convert Chat to Responses - converts chat completion requests to responses for models that only support responses
>    * Drop Unsupported Params - drops unsupported parameters based on model catalog allowlist
>    * Convert Unsupported Params Values - converts parameter values the model cannot accept, such as a token cap above the model limit, to values it can. See the list of supported parameters below.
>    * Azure DeepSeek - converts Azure DeepSeek responses requests to chat completions so reasoning is preserved for coding harnesses
>    * Reasoning-only models to Responses - routes chat completion requests to the Responses API for models that cannot reason with tool calls on chat completions
>    * Emulate Decisions API on non-decision models - answers decision requests for models without a native decisions endpoint through the Responses API
> 4. Save your configuration
>
>    Compatibility Settings

> [tab] Configuration File
>
> ```json theme={null}
> {
>   "client_config": {
>     "compat": {
>       "convert_text_to_chat": true,
>       "convert_chat_to_responses": true,
>       "should_drop_params": true,
>       "should_convert_params": true,
>       "azure_deepseek": true,
>       "force_reasoning_only_models_to_responses": true,
>       "convert_decision_to_responses": false
>     }
>   }
> }
> ```

## Supported Parameters

The following parameter values are converted to values the model accepts:

| Parameter | Original Value | Transformed Value | Provider |
| - | - | - | - |
| max_completion_tokens / max_tokens (chat), max_output_tokens (responses), max_tokens (text) | Above the model's max_output_tokens | The model's max_output_tokens | Every model with a known output limit |
| Same as above | Below the model's min_output_tokens | The model's min_output_tokens | Models whose catalog row sets min_output_tokens |
| reasoning.max_tokens | Sent with a token cap that was lowered | Scaled by the same ratio as the cap | Every model with a known output limit |
| reasoning.max_tokens | Outside the model's thinking-budget range | The nearest end of the range | Claude, Gemini 2.5, and models whose catalog row sets reasoning_budget |
| reasoning.max_tokens | At or above the lowered cap, or the model's max_output_tokens when no cap was sent | One below that cap | Every model with a known output limit |

Limits come from the model catalog, with built-in fallbacks for Claude output limits and Claude and Gemini 2.5 thinking budgets. Only values present in the request are changed; none are added. Budgets of 0 and -1 are left as sent. The conversion runs again for each fallback, so every fallback model is fitted to its own limits. Each conversion is logged as a warning on the request, for example max_output_tokens: 1000000 -> 65536.

developer role messages are mapped to system by the Gemini, Vertex and Bedrock providers themselves, so that works without this setting.

Namespace-scoped tools are no longer handled by this plugin. Bifrost core flattens them for every provider whose wire does not support the namespace tool type, renames each nested function to <namespace>__<function> so names stay unique, and maps returned function_call items back to the original name plus namespace.

## Supported Providers

Text completion to chat completion conversion works with any provider that supports chat completions but lacks native text completion support:

| Provider | Native Text Completion | With Fallback |
| - | - | - |
| OpenAI (GPT-4, GPT-3.5-turbo) | No | Yes |
| Anthropic (Claude) | No | Yes |
| Groq | No | Yes |
| Gemini | No | Yes |
| Mistral | No | Yes |
| Bedrock | Varies by model | Yes |

Chat completion to responses conversion works with any provider that supports responses but lacks native chat completion support:

| Provider | Native Chat Completion | With Fallback |
| - | - | - |
| OpenAI (o1-pro) | No | Yes |
