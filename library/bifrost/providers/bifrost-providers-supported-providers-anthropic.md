---
title: "Anthropic"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Anthropic."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-2.md
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Anthropic.

> Anthropic API conversion guide - structural differences, message handling, thinking/reasoning, and tool conversion

## Overview

Anthropic has significant structural differences from OpenAI's format. Bifrost performs extensive conversion including:

* System message extraction - Removed from messages array, placed in separate system field
* Tool message grouping - Consecutive tool messages merged into single user message
* Thinking block transformation - reasoning parameters mapped to Anthropic's thinking structure
* Parameter renaming - e.g., max_completion_tokens → max_tokens, stop → stop_sequences
* Content format conversion - Images, files, and other content types adapted to Anthropic's schema

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/messages |
| Responses API | ✅ | ✅ | /v1/messages |
| Text Completions | ✅ | ❌ | /v1/complete |
| Embeddings | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Files | ✅ | - | /v1/files |
| Batch | ✅ | - | /v1/messages/batches |
| List Models | ✅ | - | /v1/models |

> [!NOTE]
>
> Unsupported Operations (❌): Embeddings, Speech, Transcriptions, and Image Generation are not supported by the upstream Anthropic API. These return UnsupportedOperationError.

## Setup & Configuration

Configure Anthropic as a provider.

> [tab] Web UI
>
> Anthropic provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Anthropic under Configured Providers. If it is missing, click on Add New Provider and select Anthropic.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.ANTHROPIC_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "anthropic": {
>       "keys": [
>         {
>           "name": "anthropic-key-1",
>           "value": "env.ANTHROPIC_API_KEY",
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
> case schemas.Anthropic:
> return []schemas.Key{{
>         Name:   "anthropic-key-1",
>         Value:  *schemas.NewSecretVar("env.ANTHROPIC_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

Use network_config.beta_header_overrides when you need to override the default Anthropic beta-header support matrix for a provider.
