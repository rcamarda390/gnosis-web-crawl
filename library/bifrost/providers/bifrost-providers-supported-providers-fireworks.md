---
title: "Fireworks"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Fireworks."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks-2.md
---

# Fireworks

> Source: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Fireworks.

> Fireworks API conversion guide covering native chat, responses, completions, embeddings, decisions, streaming, and Fireworks-specific parameter handling

## Overview

Fireworks is an OpenAI-compatible provider in Bifrost with native support for:

* Chat Completions via /v1/chat/completions
* Responses API via /v1/responses
* Text Completions via /v1/completions
* Embeddings via /v1/embeddings
* Decisions via /v1/systemone, for the Rune decision model
* Streaming for chat, responses, and completions
* Tool calling for chat and responses
* Optional Anthropic-compatible mode via /v1/messages, enabled per key or per alias with use_anthropic_endpoints

Unless noted below, Fireworks follows the standard OpenAI-compatible request and response behavior described in [OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint (default) | Endpoint (use_anthropic_endpoints: true) |
| - | - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions | /v1/messages |
| Responses API | ✅ | ✅ | /v1/responses | /v1/messages |
| Text Completions | ✅ | ✅ | /v1/completions | /v1/completions (unaffected) |
| Embeddings | ✅ | ❌ | /v1/embeddings | /v1/embeddings (unaffected) |
| Decisions | ✅ | ❌ | /v1/systemone | /v1/systemone (unaffected) |
| List Models | ✅ | - | /v1/models | /v1/models (unaffected) |
| Images | ❌ | ❌ | - | - |
| Speech / Transcription | ❌ | ❌ | - | - |
| Files | ❌ | ❌ | - | - |
| Batch | ❌ | ❌ | - | - |
| Count Tokens | ❌ | ❌ | - | - |

> [!NOTE]
>
> By default, Fireworks Responses support is native in Bifrost. Requests are sent to Fireworks’ /v1/responses endpoint directly, so fields such as previous_response_id, max_tool_calls, and store are preserved. With use_anthropic_endpoints on, Responses are converted to the Anthropic Messages format instead, and those Responses-only fields do not apply.

## Setup & Configuration

Configure Fireworks as a provider.

> [tab] Web UI
>
> Fireworks AI provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Fireworks under Configured Providers. If it is missing, click on Add New Provider and select Fireworks.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.FIREWORKS_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "fireworks": {
>       "keys": [
>         {
>           "name": "fireworks-key-1",
>           "value": "env.FIREWORKS_API_KEY",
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
> case schemas.Fireworks:
> return []schemas.Key{{
>         Name:   "fireworks-key-1",
>         Value:  *schemas.NewSecretVar("env.FIREWORKS_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```
