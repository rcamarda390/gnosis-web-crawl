---
title: "DeepSeek: Anthropic-Compatible Endpoints (optional)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use DeepSeek: Anthropic-Compatible Endpoints (optional)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-3.md
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use DeepSeek: Anthropic-Compatible Endpoints (optional).

## Anthropic-Compatible Endpoints (optional)

DeepSeek exposes an Anthropic-compatible Messages endpoint (/anthropic/v1/messages) alongside its default OpenAI-compatible Chat Completions API. Setting use_anthropic_endpoints routes Chat Completions and the Responses API through that endpoint instead — Text Completions are unaffected and always use /beta/completions.

The setting can be configured per key, and overridden per model alias:

* Key-level - Sets the default endpoint mode for every request made with that key.
* Alias-level - Overrides the key-level default for a single alias, so one key can serve some aliases through the OpenAI-compatible endpoints and others through the Anthropic-compatible endpoint.

If neither is set, requests fall back to DeepSeek's OpenAI-compatible endpoints.

> [tab] Web UI
>
> On the key form, toggle Use Anthropic Endpoints (off by default). To override this for a specific alias, open that alias's expanded row in the deployments table and toggle Use Anthropic endpoints under Deepseek overrides — this takes priority over the key-level setting for that alias only.

> [tab] API
>
> The use_anthropic_endpoints boolean is part of the same key payload used by [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md), and the alias payload for that key's models entries.

## Anthropic-Compatible Endpoints (optional) (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "deepseek": {
>       "keys": [
>         {
>           "name": "deepseek-key-1",
>           "value": "env.DEEPSEEK_API_KEY",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0,
>           "use_anthropic_endpoints": true
>         }
>       ]
>     }
>   }
> }
> ```
>
> To override this per-alias (for example, on a virtual key's model config), set use_anthropic_endpoints alongside the alias's model_id:
>
> ```json theme={null}
> {
>   "model_id": "deepseek-v4-flash",
>   "use_anthropic_endpoints": false
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | use_anthropic_endpoints | boolean | No | Routes chat completions and responses requests through Anthropic-compatible endpoints. Default: false. |

## 1. Chat Completions

## Request Parameters

By default, DeepSeek Chat Completions use DeepSeek's OpenAI-compatible /chat/completions endpoint, authenticated with Authorization: Bearer <key>. For the full parameter reference and message conversion behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

When use_anthropic_endpoints is enabled, requests are sent instead to DeepSeek's Anthropic-compatible endpoint (/anthropic/v1/messages), authenticated with x-api-key: <key>, and built using the shared Anthropic converters. For that parameter reference and message conversion behavior, see [Anthropic Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md).

## Authentication

| Mode | Header |
| - | - |
| Default (OpenAI-compatible) | Authorization: Bearer <key> |
| use_anthropic_endpoints: true | x-api-key: <key> |

Bifrost sets the correct header automatically based on the resolved endpoint mode for the request.

## Reasoning Parameter

* Default (OpenAI-compatible): Reasoning parameters follow the same conventions as the [OpenAI provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) (for example, reasoning.effort).
* use_anthropic_endpoints: true: Reasoning/thinking parameters are mapped through the Anthropic converters (reasoning → thinking), the same as the [Anthropic provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md). Reasoning effort is sent as output_config.effort (Anthropic's own field placement), not nested under thinking.reasoning_effort as DeepSeek's native API documents it.
