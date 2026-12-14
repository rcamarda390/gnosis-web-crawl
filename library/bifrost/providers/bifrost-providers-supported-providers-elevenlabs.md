---
title: "ElevenLabs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-2.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs.

> ElevenLabs API conversion guide - text-to-speech, speech-to-text, real-time transcription, incremental speech sessions, native routes, and model management

## Overview

ElevenLabs is a specialized audio provider for text-to-speech and speech-to-text operations. Bifrost performs conversions including:

* Model ID mapping - Uses provider model identifier directly
* Voice configuration - Maps voice settings (stability, similarity, boost, speed, style)
* Response format conversion - Speech format handling (MP3, Opus, PCM/WAV)
* Timestamp support - Character-level timing alignment for TTS
* Transcription with alignment - Word and character-level timing, diarization, and additional formats
* Real-time transcription - A Scribe WebSocket is translated to OpenAI Realtime transcription events on /v1/realtime?intent=transcription
* Speech sessions - Text that arrives in pieces is spoken over one WebSocket on /v1/audio/speech/stream
* Native routes - An ElevenLabs SDK pointed at /elevenlabs calls the endpoints Bifrost serves natively, and the rest of the ElevenLabs API is on /elevenlabs_passthrough
* Pronunciation dictionaries - Support for custom pronunciation rules
* Voice quality parameters - Stability, similarity boost, and speaker boost controls

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Speech (TTS) | ✅ | ✅ | /v1/text-to-speech/{voice_id}, /v1/text-to-speech/{voice_id}/stream |
| Speech session (incremental TTS) | - | ✅ | /v1/text-to-dialogue/stream-input |
| Sound Effects (Text-to-Sound) | ✅ | - | /v1/sound-generation |
| Transcriptions (STT) | ✅ | - | /v1/speech-to-text |
| Real-time transcription | - | ✅ | /v1/speech-to-text/realtime |
| List Models | ✅ | - | /v1/models |
| Chat Completions | ❌ | ❌ | - |
| Responses API | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Chat Completions, Responses API, Text Completions, and Embeddings are not supported by ElevenLabs (audio-focused provider). These return UnsupportedOperationError.
>
> Note: ElevenLabs also supports a "Speech with Timestamps" endpoint at /v1/text-to-speech/{voice_id}/with-timestamps (non-streaming only) for enhanced timestamp information.

> [!NOTE]
>
> ElevenLabs SDKs, and HTTP or WebSocket clients written for ElevenLabs, can also call Bifrost under the /elevenlabs base URL. Their requests are forwarded to ElevenLabs as sent, with no conversion. See the [ElevenLabs SDK integration](by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview.md).

## Setup & Configuration

Configure ElevenLabs as a provider.

> [tab] Web UI
>
> ElevenLabs provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for ElevenLabs under Configured Providers. If it is missing, click on Add New Provider and select ElevenLabs.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.ELEVENLABS_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "elevenlabs": {
>       "keys": [
>         {
>           "name": "elevenlabs-key-1",
>           "value": "env.ELEVENLABS_API_KEY",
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
> case schemas.Elevenlabs:
> return []schemas.Key{{
>         Name:   "elevenlabs-key-1",
>         Value:  *schemas.NewSecretVar("env.ELEVENLABS_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

For text-to-speech calls, the Bifrost model is the ElevenLabs voice ID unless you pass a provider-specific voice override in the request.

## 1. Speech (Text-to-Speech)
