---
title: "Groq"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/groq.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Groq."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-groq-2.md
---

# Groq

> Source: https://docs.getbifrost.ai/providers/supported-providers/groq.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Groq.

> Groq API conversion guide - OpenAI-compatible format, parameter handling, text completion fallback, streaming, and tool support

## Overview

Groq is an OpenAI-compatible provider offering the same API interface with identical parameter handling. Bifrost delegates most functionality to the OpenAI provider implementation with minimal modifications. Key features:

* Full OpenAI compatibility - Identical request/response format
* Streaming support - Server-Sent Events with delta-based updates
* Tool calling - Complete function definition and execution support
* Text completion fallback - Via litellm compatibility mode when enabled
* Parameter filtering - Removes unsupported OpenAI-specific fields

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions |
| Text Completions | ⚠️ | ⚠️ | Via internal conversion |
| List Models | ✅ | - | /v1/models |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Text Completions (⚠️): Not supported natively by Groq. When enabled via x-litellm-fallback context, Bifrost internally converts text completion requests to chat completion requests, processes them through Chat Completions, and converts the response back to text completion format.
>
> Unsupported Operations (❌): Embeddings, Image Generation, Speech, Transcriptions, Files, and Batch are not supported by the upstream Groq API. These return UnsupportedOperationError.

## Setup & Configuration

Configure Groq as a provider.

> [tab] Web UI
>
> Groq provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Groq under Configured Providers. If it is missing, click on Add New Provider and select Groq.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.GROQ_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "groq": {
>       "keys": [
>         {
>           "name": "groq-key-1",
>           "value": "env.GROQ_API_KEY",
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
> case schemas.Groq:
> return []schemas.Key{{
>         Name:   "groq-key-1",
>         Value:  *schemas.NewSecretVar("env.GROQ_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Chat Completions

## Request Parameters

Groq supports all standard OpenAI chat completion parameters. For full parameter reference and behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Dropped Parameters

These parameters are silently removed before sending to Groq:

* prompt_cache_key - Not supported
* verbosity - Anthropic-specific
* store - Not supported
* service_tier - Not supported

### Reasoning Parameter

Groq supports reasoning via the standard reasoning_effort field:

```json theme={null}
// Request with reasoning
{
  "model": "llama-3.3-70b-versatile",
  "messages": [...],
  "reasoning_effort": "high"
}
```

Bifrost converts from the internal Reasoning structure to reasoning_effort string.

## Message Conversion

Groq uses OpenAI message format with the following content type limitations:

Content Types Supported:

* ✅ Text content (strings)
* ❌ Images (neither URL nor base64)
* ❌ Audio input
* ❌ Files

For all other message handling, tools, responses, and streaming formats, refer to [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).
