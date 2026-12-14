---
title: "Nebius"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/nebius.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Nebius."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-nebius-2.md
---

# Nebius

> Source: https://docs.getbifrost.ai/providers/supported-providers/nebius.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Nebius.

> Nebius API conversion guide - OpenAI-compatible format, parameter handling, streaming, embeddings, and special features

## Overview

Nebius is an OpenAI-compatible provider offering comprehensive API support. Bifrost delegates to the OpenAI implementation with standard parameter filtering. Key features:

* Full OpenAI compatibility - Chat, text completion, embeddings, and responses
* Streaming support - Server-Sent Events with delta-based updates
* AI Project ID - Nebius-specific project identifier support
* Tool calling - Complete function definition and execution
* Parameter filtering - Removes unsupported OpenAI-specific fields

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions |
| Text Completions | ✅ | ✅ | /v1/completions |
| Embeddings | ✅ | - | /v1/embeddings |
| Image Generation | ✅ | - | /v1/images/generations |
| List Models | ✅ | - | /v1/models |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Speech, Transcriptions, Files, and Batch are not supported by the upstream Nebius API. These return UnsupportedOperationError.

## Setup & Configuration

Configure Nebius as a provider.

> [tab] Web UI
>
> Nebius provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Nebius under Configured Providers. If it is missing, click on Add New Provider and select Nebius.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.NEBIUS_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "nebius": {
>       "keys": [
>         {
>           "name": "nebius-key-1",
>           "value": "env.NEBIUS_API_KEY",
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
> case schemas.Nebius:
> return []schemas.Key{{
>         Name:   "nebius-key-1",
>         Value:  *schemas.NewSecretVar("env.NEBIUS_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Chat Completions

## Request Parameters

Nebius supports all standard OpenAI chat completion parameters. For full parameter reference and behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Nebius-Specific Parameters

ai\_project\_id (Optional):

Nebius allows specifying a project ID for resource organization:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "nebius/model-name",
>     "messages": [...],
>     "ai_project_id": "project-123"
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> request := &schemas.BifrostChatRequest{
>     Model: "model-name",
>     Input: messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "ai_project_id": "project-123",
>         },
>     },
> }
> ```

The ai_project_id is appended as a query parameter to the request URL.

### Filtered Parameters

Removed for Nebius compatibility:

* prompt_cache_key - Not supported
* verbosity - Anthropic-specific
* store - Not supported
* service_tier - Not supported

Nebius supports all standard OpenAI message types, tools, responses, and streaming formats. For details on message handling, tool conversion, responses, and streaming, refer to [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).
