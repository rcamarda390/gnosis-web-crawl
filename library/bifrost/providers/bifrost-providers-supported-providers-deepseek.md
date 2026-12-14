---
title: "DeepSeek"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use DeepSeek."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-2.md
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use DeepSeek.

> DeepSeek API conversion guide - OpenAI-compatible chat and responses by default, optional per-key/per-alias Anthropic-compatible endpoints, OpenAI-compatible beta text completions, streaming, tool calling, and reasoning

## Overview

DeepSeek is a provider with a dedicated Bifrost provider implementation. By default, Chat Completions, the Responses API, and Text Completions all use DeepSeek's OpenAI-compatible endpoints. Each key (or an individual alias) can opt into routing Chat Completions and the Responses API through DeepSeek's Anthropic-compatible endpoint instead, using the use_anthropic_endpoints toggle. Key characteristics:

* OpenAI-compatible by default - Chat Completions use /chat/completions, authenticated with a bearer token
* Optional Anthropic-compatible mode - Set use_anthropic_endpoints on a key (or override it per-alias) to route Chat Completions and the Responses API through /anthropic/v1/messages, authenticated with x-api-key, using the shared Anthropic request/response converters
* Streaming support - Server-Sent Events for chat, responses, and text completions, in both endpoint modes
* Tool calling - Function tools are supported on both the OpenAI-compatible and Anthropic-compatible paths
* Reasoning support - Reasoning parameters are mapped through the OpenAI converters by default, or the Anthropic converters when Anthropic-compatible mode is enabled
* Beta text completions - Text/FIM completions always use DeepSeek's OpenAI-compatible /beta/completions endpoint, regardless of use_anthropic_endpoints

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint (default) | Endpoint (use_anthropic_endpoints: true) |
| - | - | - | - | - |
| Chat Completions | ✅ | ✅ | /chat/completions | /anthropic/v1/messages |
| Responses API | ✅ | ✅ | /chat/completions (via Chat Completions fallback) | /anthropic/v1/messages |
| Text Completions | ✅ | ✅ | /beta/completions | /beta/completions (unaffected) |
| List Models | ✅ | - | /models | /models (unaffected) |
| Embeddings | ❌ | ❌ | - | - |
| Image Generation | ❌ | ❌ | - | - |
| Speech (TTS) | ❌ | ❌ | - | - |
| Transcriptions (STT) | ❌ | ❌ | - | - |
| Files | ❌ | ❌ | - | - |
| Batch | ❌ | ❌ | - | - |

> [!NOTE]
>
> Unsupported Operations (❌): Embeddings, Image Generation, Speech, Transcriptions, Files, Batch, cached content, containers, token counting, compaction, OCR, rerank, video, and passthrough are not supported by the upstream DeepSeek API through this provider. These return UnsupportedOperationError.

## Setup & Configuration

Configure DeepSeek as a provider.

> [tab] Web UI
>
> DeepSeek provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for DeepSeek under Configured Providers. If it is missing, click on Add New Provider and select DeepSeek.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.DEEPSEEK_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Leave Use Anthropic Endpoints off to use DeepSeek's OpenAI-compatible endpoints (the default), or turn it on to route Chat Completions and the Responses API through DeepSeek's Anthropic-compatible endpoint instead. See Anthropic-Compatible Endpoints below.
> 7. Save the provider configuration.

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
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.DeepSeek:
> return []schemas.Key{{
>         Name:   "deepseek-key-1",
>         Value:  *schemas.NewSecretVar("env.DEEPSEEK_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```
