---
title: "OpenCode"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/opencode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenCode."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-opencode-2.md
---

# OpenCode

> Source: https://docs.getbifrost.ai/providers/supported-providers/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenCode.

> OpenCode Zen and Go API gateway providers — OpenAI-compatible format, multi-model access, pay-as-you-go (Zen) and subscription (Go) gateways

## Overview

OpenCode provides two AI gateway providers — OpenCode Zen (pay-as-you-go) and OpenCode Go (subscription-based). Both expose an OpenAI-compatible API that proxies to a curated set of models from multiple underlying providers (OpenAI, Anthropic, Google, DeepSeek, xAI, Kimi, Qwen, MiniMax, GLM, and more).

Bifrost implements both providers through a shared codebase, differing only in default base URL and provider key.

Key features:

* Full OpenAI compatibility — Standard Chat Completions /v1/chat/completions format
* Multi-model access — GPT, Claude, Gemini, DeepSeek, Grok, Kimi, Qwen, and more through a single API key
* Curated quality — Models are tested and verified by the OpenCode team for coding agent performance
* Two gateways — Zen (pay-as-you-go with per-token billing) and Go (subscription-based)
* Streaming support — Server-Sent Events with delta-based updates
* Reasoning — Chat models return reasoning content and reasoning_tokens in usage

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions (converted) |
| List Models | ✅ | - | /v1/models |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Embeddings, Image Generation, Speech, Transcriptions, Files, and Batch are not supported by the OpenCode API. These return UnsupportedOperationError.

## Choosing a Gateway

| | OpenCode Zen | OpenCode Go |
| - | - | - |
| Billing | Pay-as-you-go (per token) | Subscription-based |
| Base URL | https://opencode.ai/zen | https://opencode.ai/zen/go |
| Provider key | opencode-zen | opencode-go |
| API key | From [opencode.ai/auth](https://opencode.ai/auth) | From OpenCode Go subscription |
| Models | Full catalog (\~50 models) | Curated subset |

Configure either provider (or both) in Bifrost:

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for OpenCode Zen or OpenCode Go under Configured Providers. If missing, click Add New Provider and select the desired provider.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your OpenCode API key directly or use an environment variable (for example, env.OPENCODE_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json (Zen)
>
> ```json theme={null}
> {
>   "providers": {
>     "opencode-zen": {
>       "keys": [
>         {
>           "name": "zen-key-1",
>           "value": "env.OPENCODE_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```
>
> The default Base URL is https://opencode.ai/zen. Override via network_config.base_url if needed.

> [tab] config.json (Go)
>
> ```json theme={null}
> {
>   "providers": {
>     "opencode-go": {
>       "keys": [
>         {
>           "name": "go-key-1",
>           "value": "env.OPENCODE_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```
>
> The default Base URL is https://opencode.ai/zen/go. Override via network_config.base_url if needed.

## Choosing a Gateway (cont. 1)

> [tab] Go SDK
>
> For OpenCode Zen:
>
> ```go theme={null}
> case schemas.OpencodeZen:
> return []schemas.Key{{
>         Name:   "zen-key-1",
>         Value:  *schemas.NewSecretVar("env.OPENCODE_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```
>
> For OpenCode Go:
>
> ```go theme={null}
> case schemas.OpencodeGo:
> return []schemas.Key{{
>         Name:   "go-key-1",
>         Value:  *schemas.NewSecretVar("env.OPENCODE_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```
