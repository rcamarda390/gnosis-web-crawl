---
title: "SGLang"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sgl.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SGLang."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl-2.md
---

# SGLang

> Source: https://docs.getbifrost.ai/providers/supported-providers/sgl.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SGLang.

> SGL/SGLang API conversion guide - OpenAI-compatible format, parameter handling, streaming, tool support

## Overview

SGL (SGLang) is an OpenAI-compatible local/remote inference engine used for serving models with high throughput. By default Bifrost delegates operations to the OpenAI provider implementation; Chat Completions and the Responses API can instead be routed through SGLang's Anthropic-compatible Messages endpoint. Key features:

* OpenAI API compatibility - Identical request/response format
* Optional Anthropic-compatible mode - Route chat and responses through /v1/messages with use_anthropic_endpoints
* Full streaming support - Server-Sent Events with usage tracking
* Tool calling - Complete function definition and execution
* Text embeddings - Support for embedding models
* Parameter filtering - Removes unsupported fields for compatibility

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint (default) | Endpoint (use_anthropic_endpoints: true) |
| - | - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions | /v1/messages |
| Responses API | ✅ | ✅ | /v1/chat/completions | /v1/messages |
| Text Completions | ✅ | ✅ | /v1/completions | /v1/completions (unaffected) |
| Embeddings | ✅ | - | /v1/embeddings | /v1/embeddings (unaffected) |
| List Models | ✅ | - | /v1/models | /v1/models (unaffected) |
| Count Tokens | ✅ | - | /v1/messages/count_tokens | /v1/messages/count_tokens (always) |
| Decisions | ✅ | - | /v1/systemone | /v1/systemone (unaffected) |
| Image Generation | ❌ | ❌ | - | - |
| Speech (TTS) | ❌ | ❌ | - | - |
| Transcriptions (STT) | ❌ | ❌ | - | - |
| Files | ❌ | ❌ | - | - |
| Batch | ❌ | ❌ | - | - |

> [!NOTE]
>
> Unsupported Operations (❌): Speech, Transcriptions, Files, and Batch are not supported by the upstream SGL API. These return UnsupportedOperationError.
>
> SGL is typically self-hosted. Ensure BaseURL is configured correctly pointing to your SGL instance (e.g., http://localhost:8000).

## Setup & Configuration

Configure SGLang as a provider.

> [tab] Web UI
>
> SGLang provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for SGLang under Configured Providers. If it is missing, click on Add New Provider and select SGLang.
> 2. Click Add New Server or edit an existing key.
> 3. Set a name for your key.
> 4. Leave API Key blank for local servers. If your endpoint requires auth, paste a bearer token directly or use an environment variable.
> 5. Set SGLang URL to http://localhost:8000 or your remote SGLang endpoint.
> 6. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 7. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "sgl": {
>       "keys": [
>         {
>           "name": "sgl-local",
>           "value": "",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0,
>           "sgl_key_config": {
>             "url": "http://localhost:8000"
>           }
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
> case schemas.SGL:
> return []schemas.Key{{
>         Name:   "sgl-local",
>         Value:  *schemas.NewSecretVar(""),
>         Models: []string{"*"},
>         Weight: 1.0,
>         SGLKeyConfig: &schemas.SGLKeyConfig{
>             URL: *schemas.NewSecretVar("http://localhost:8000"),
>         },
>     }}, nil
> ```
