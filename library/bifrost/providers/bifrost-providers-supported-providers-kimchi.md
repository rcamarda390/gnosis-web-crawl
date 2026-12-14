---
title: "Kimchi"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/kimchi.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Kimchi."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-kimchi-2.md
---

# Kimchi

> Source: https://docs.getbifrost.ai/providers/supported-providers/kimchi.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Kimchi.

> Kimchi API conversion guide - OpenAI-compatible format, streaming, tool calling, reasoning, embeddings, and long-running stream behavior

## Overview

[Kimchi](https://kimchi.dev) is an OpenAI-compatible provider that serves open-weight models such as DeepSeek, GLM, MiniMax and Kimi. Bifrost delegates to the OpenAI implementation with standard parameter handling. Key characteristics:

* OpenAI API compatibility - Same request and response format as OpenAI
* Full streaming support - Server-Sent Events with usage tracking
* Tool calling - Function definitions and tool choice in the OpenAI schema
* Reasoning - Reasoning models return reasoning_content, which Bifrost maps to the message's reasoning
* Embeddings - OpenAI-compatible /v1/embeddings
* Responses API - Converted to Chat Completions

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions |
| List Models | ✅ | - | /v1/models |
| Embeddings | ✅ | - | /v1/embeddings |
| Text Completions | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Text Completions, Image Generation, Speech, Transcriptions, Files, and Batch return UnsupportedOperationError. Kimchi does not serve the legacy /v1/completions endpoint.

## Setup & Configuration

Bifrost calls https://llm.kimchi.dev/openai by default and sends the Kimchi API key as a bearer token. Bifrost appends the /v1/... paths itself. To create an API key, see the [Kimchi documentation](https://docs.kimchi.dev).

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for Kimchi under Configured Providers. If it is missing, click on Add New Provider and select Kimchi.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.KIMCHI_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "kimchi": {
>       "keys": [
>         {
>           "name": "kimchi-key-1",
>           "value": "env.KIMCHI_API_KEY",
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
> case schemas.Kimchi:
> return []schemas.Key{{
>         Name:   "kimchi-key-1",
>         Value:  *schemas.NewSecretVar("env.KIMCHI_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Chat Completions

## Request Parameters

Kimchi supports the standard OpenAI chat completion parameters. For the full parameter reference and behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kimchi/deepseek-v4.1-flash",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### Filtered Parameters

Removed before the request is sent, as for other OpenAI-compatible providers:

* prediction
* prompt_cache_key, prompt_cache_retention, prompt_cache_options
* verbosity
* store
* web_search_options

### Reasoning

Reasoning models such as glm-5.3-flash return their thinking in reasoning_content, both in full responses and in stream deltas. Bifrost maps it to the message's reasoning field and returns it under both reasoning and reasoning_content. Reasoning tokens are reported in usage.completion_tokens_details.reasoning_tokens.
