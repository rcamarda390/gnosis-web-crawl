---
title: "Google Gemini"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-2.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini.

> Google Gemini API conversion guide - request/response transformation, message conversion, tool handling, and streaming behavior

## Overview

Google Gemini's API has different structure from OpenAI. Bifrost performs extensive conversion including:

* Role remapping - "assistant" → "model", system messages integrated into main flow
* Message grouping - Consecutive tool responses merged into single user message
* Parameter renaming - e.g., max_completion_tokens → maxOutputTokens, stop → stopSequences
* Function call handling - Tool call ID preservation and thought signature support
* Content modality - Support for text, images, video, code execution, and thought content
* Thinking/Reasoning - Thinking configuration mapped to Bifrost reasoning structure

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1beta/models/{model}:generateContent |
| Responses API | ✅ | ✅ | /v1beta/models/{model}:generateContent |
| Speech (TTS) | ✅ | ✅ | /v1beta/models/{model}:generateContent |
| Transcriptions (STT) | ✅ | ✅ | /v1beta/models/{model}:generateContent |
| Image Generation | ✅ | - | /v1beta/models/{model}:generateContent or /v1beta/models/{model}:predict (Imagen) |
| Image Edit | ✅ | - | /v1beta/models/{model}:generateContent or /v1beta/models/{model}:predict (Imagen) |
| Video Generation | ✅ | - | /v1beta/models/{model}:predictLongRunning |
| Image Variation | ❌ | - | Not supported |
| Embeddings | ✅ | - | /v1beta/models/{model}:embedContent |
| Files | ✅ | - | /upload/storage/v1beta/files |
| Batch | ✅ | - | /v1beta/batchJobs |
| List Models | ✅ | - | /v1beta/models |
| Decisions | ✅ | - | /v1beta/decisions (Gemini Decision models) |
| Realtime (Live) | - | ✅ | WebSocket: /v1/realtime, /genai/ws/...BidiGenerateContent |

## Setup & Configuration

Configure Gemini as a provider.

> [tab] Web UI
>
> Gemini provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Google Gemini under Configured Providers. If it is missing, click on Add New Provider and select Google Gemini.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.GEMINI_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "gemini": {
>       "keys": [
>         {
>           "name": "gemini-key-1",
>           "value": "env.GEMINI_API_KEY",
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
> case schemas.Gemini:
> return []schemas.Key{{
>         Name:   "gemini-key-1",
>         Value:  *schemas.NewSecretVar("env.GEMINI_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

Gemini uses the x-goog-api-key header for standard endpoints. Bifrost automatically selects query-parameter authentication where Gemini requires it, such as Imagen and custom endpoint flows.

## Authentication

Gemini supports API key authentication in addition to OAuth2 Bearer token authentication. The implementation conditionally uses the appropriate method based on the endpoint type.

### API Key Authentication

API key authentication is supported via two methods:

1. Header Method (standard Gemini endpoints):
   * Format: x-goog-api-key: YOUR_API_KEY header
   * Used for: Standard Gemini endpoints (e.g., /v1beta/models/{model}:generateContent)

2. Query Parameter Method (Imagen and custom endpoints):
   * Format: ?key=YOUR_API_KEY appended to request URLs
   * Used for: Imagen models and custom endpoints
   * Example: https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict?key=YOUR_API_KEY

Bifrost automatically selects the appropriate authentication method based on the endpoint type.
