---
title: "Compatibility Plugin: Enabling LiteLLM Compatibility"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Compatibility Plugin: Enabling LiteLLM Compatibility."
relates_to: ["bifrost-features-compat-plugin", "bifrost-features-compat-plugin-3"]
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Compatibility Plugin: Enabling LiteLLM Compatibility.

## Enabling LiteLLM Compatibility

<Tabs group="litellm-compat">
  <Tab title="Gateway UI">
    1. Open the Bifrost dashboard
    2. Navigate to **Settings** → **Compatibility**
    3. There you can enable the features you need:
       * **Convert Text to Chat** - converts text completion requests to chat for models that only support chat
       * **Convert Chat to Responses** - converts chat completion requests to responses for models that only support responses
       * **Drop Unsupported Params** - drops unsupported parameters based on model catalog allowlist
       * **Convert Unsupported Params Values** - converts parameter values the model cannot accept, such as a token cap above the model limit, to values it can. See the list of [supported parameters](#supported-parameters) below.
       * **Azure DeepSeek** - converts Azure DeepSeek responses requests to chat completions so reasoning is preserved for coding harnesses
    4. Save your configuration

           <img src="https://mintcdn.com/bifrost/ZGIQ7j3R8yXx5Rf-/media/compatibility-settings.png?fit=max&auto=format&n=ZGIQ7j3R8yXx5Rf-&q=85&s=8f370e6a65c86dc239922ee277d2178d" alt="Compatibility Settings" width="3018" height="1722" data-path="media/compatibility-settings.png" />
  </Tab>

  <Tab title="Configuration File">
    ```json theme={null}
    {
      "client_config": {
        "compat": {
          "convert_text_to_chat": true,
          "convert_chat_to_responses": true,
          "should_drop_params": true,
          "should_convert_params": true,
          "azure_deepseek": true
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Supported Parameters

The following parameter values are converted to values the model accepts:

| Parameter | Original Value | Transformed Value | Provider |
| - | - | - | - |
| `max_completion_tokens` / `max_tokens` (chat), `max_output_tokens` (responses), `max_tokens` (text) | Above the model's `max_output_tokens` | The model's `max_output_tokens` | Every provider whose model has `max_output_tokens` in the model catalog |
| `reasoning.max_tokens` | At or above a token cap that was just lowered | One below the lowered cap | Same as above |

The limit comes from the model catalog datasheet, per model and provider. Values are only lowered, never raised or added. A model with no `max_output_tokens` in the catalog is left untouched. Each conversion is logged as a warning on the request, for example `max_output_tokens: 1000000 -> 65536`.

`developer` role messages are mapped to `system` by the Gemini, Vertex and Bedrock providers themselves, so that works without this setting.

Namespace-scoped tools are no longer handled by this plugin. Bifrost core flattens them for every provider whose wire does not support the `namespace` tool type, renames each nested function to `<namespace>__<function>` so names stay unique, and maps returned `function_call` items back to the original `name` plus `namespace`.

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

## Behavior Details

**Model Capability Detection:**

* Bifrost uses the model catalog to check if a model supports text completion
* If the model has a "completion" mode in its pricing data, it supports text completion
* Conversion only happens when the model lacks native text completion support
