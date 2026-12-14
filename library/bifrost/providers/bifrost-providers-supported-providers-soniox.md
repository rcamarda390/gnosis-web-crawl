---
title: "Soniox"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/soniox.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Soniox."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-soniox-2.md
---

# Soniox

> Source: https://docs.getbifrost.ai/providers/supported-providers/soniox.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Soniox.

> Soniox conversion guide - async and real-time speech-to-text and text-to-speech with custom mapping

## Overview

Soniox is a speech provider. Bifrost supports its REST workloads and its real-time transcription:

* Speech-to-Text (async) - One transcription call uploads the audio, creates a Soniox job, polls it to completion, reads the transcript, and then tries to delete the job and the uploaded file in the background
* Real-time Speech-to-Text - A Soniox WebSocket stream is translated to OpenAI Realtime transcription events on /v1/realtime?intent=transcription
* Text-to-Speech - Soniox streams audio as the body of POST /tts; Bifrost returns it whole, forwards the chunks, or serves incremental WebSocket sessions
* Model listing - Soniox lists speech-to-text and text-to-speech models on separate endpoints; Bifrost merges them
* Authentication - Authorization: Bearer <key> on every call

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Speech (TTS) | ✅ | ✅ | /tts |
| Transcription (STT) | ✅ | ❌ | /v1/files, /v1/transcriptions |
| Real-time transcription | - | ✅ | /transcribe-websocket |
| List Models | ✅ | - | /v1/models, /v1/tts-models |
| Chat Completions | ❌ | ❌ | - |
| Responses API | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Chat, Responses, Text Completions, Embeddings, Images, Files, Batch, and streaming transcription over HTTP return UnsupportedOperationError. Real-time transcription is served on /v1/realtime only.

## Setup & Configuration

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for Soniox under Configured Providers. If it is missing, click on Add New Provider and select Soniox.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.SONIOX_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "soniox": {
>       "keys": [
>         {
>           "name": "soniox-key-1",
>           "value": "env.SONIOX_API_KEY",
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
> case schemas.Soniox:
> return []schemas.Key{{
>         Name:   "soniox-key-1",
>         Value:  *schemas.NewSecretVar("env.SONIOX_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## 1. Speech (Text-to-Speech)

Soniox returns raw audio as a chunked response body. Bifrost returns the full body for a unary request, and forwards each chunk as a speech.audio.delta event for a streaming request, followed by speech.audio.done. For text that arrives in pieces, open a WebSocket session on /v1/audio/speech/stream.

### Parameter Mapping

| Bifrost Field | Soniox Field | Notes |
| - | - | - |
| model | model | For example tts-rt-v2 |
| input | text | |
| voice | voice | Required. A voice name such as Daniel; the list is Soniox's GET /v1/tts-models |
| language_code | language | Required. A code such as hi or en; there is no default |
| response_format | audio_format | mp3, opus, aac, flac, wav pass through, pcm becomes pcm_s16le, empty becomes mp3. Native values such as pcm_mulaw are sent unchanged |
| speed | speed | 0.7 to 1.3 |
| sample_rate, bitrate, reduce_silence, client_reference_id (extra params) | same names | |

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  --output speech.mp3 \
  -d '{
    "model": "soniox/tts-rt-v2",
    "input": "नमस्ते, यह एक परीक्षण है।",
    "voice": "Daniel",
    "language_code": "hi",
    "response_format": "mp3"
  }'
```
