---
title: "Sarvam AI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Sarvam AI."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sarvam-2.md
---

# Sarvam AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Sarvam AI.

> Sarvam AI conversion guide - OpenAI-compatible Token Factory chat (v2) plus Indic text-to-speech (Bulbul) and speech-to-text (Saaras/Saarika) with custom mapping

## Overview

Sarvam AI is a voice and LLM provider focused on Indian languages (10 Indic languages + English). Bifrost supports both its text and voice workloads:

* OpenAI-compatible chat (Token Factory v2) - Chat completions delegate to the shared OpenAI implementation; Bifrost targets Sarvam's /v2 API
* Text-to-Speech (Bulbul) - Custom mapping; Sarvam returns base64-encoded audio in a JSON audios[] array rather than raw binary
* Speech-to-Text (Saaras/Saarika) - Custom mapping; multipart upload with Sarvam-specific response fields (transcript, timestamps, diarized_transcript)
* Decisions (Sarvam Prism) - Custom mapping to Sarvam's System One API; returns calibrated probabilities for noul, choice, and score questions
* Dual authentication - Chat and decisions use Authorization: Bearer; voice endpoints use the api-subscription-key header

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v2/chat/completions |
| Responses API | ✅ | ✅ | /v2/chat/completions |
| Decisions | ✅ | - | /v2/systemone |
| Speech (TTS) | ✅ | ✅ | /text-to-speech, /text-to-speech/stream |
| Transcription (STT) | ✅ | ❌ | /speech-to-text |
| List Models | ✅ | - | /v2/models |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Text Completions, Embeddings, Images, Files, Batch, and streaming transcription are not offered by the upstream Sarvam API. These return UnsupportedOperationError.

## Setup & Configuration

Configure Sarvam AI as a provider. The same API key works for both chat and voice.

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for Sarvam AI under Configured Providers. If it is missing, click on Add New Provider and select Sarvam AI.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.SARVAM_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "sarvam": {
>       "keys": [
>         {
>           "name": "sarvam-key-1",
>           "value": "env.SARVAM_API_KEY",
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
> case schemas.Sarvam:
> return []schemas.Key{{
>         Name:   "sarvam-key-1",
>         Value:  *schemas.NewSecretVar("env.SARVAM_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```
