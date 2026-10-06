---
title: "ElevenLabs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ElevenLabs."
relates_to: ["bifrost-providers-supported-providers-elevenlabs-2"]
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ElevenLabs.

> ElevenLabs API conversion guide - text-to-speech, speech-to-text, voice settings, and model management

## Overview

ElevenLabs is a specialized audio provider for text-to-speech and speech-to-text operations. Bifrost performs conversions including:

* **Model ID mapping** - Uses provider model identifier directly
* **Voice configuration** - Maps voice settings (stability, similarity, boost, speed, style)
* **Response format conversion** - Speech format handling (MP3, Opus, PCM/WAV)
* **Timestamp support** - Character-level timing alignment for TTS
* **Transcription with alignment** - Word and character-level timing, diarization, and additional formats
* **Pronunciation dictionaries** - Support for custom pronunciation rules
* **Voice quality parameters** - Stability, similarity boost, and speaker boost controls

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Speech (TTS) | ✅ | ✅ | `/v1/text-to-speech/{voice_id}` |
| Sound Effects (Text-to-Sound) | ✅ | - | `/v1/sound-generation` |
| Transcriptions (STT) | ✅ | - | `/v1/speech-to-text` |
| List Models | ✅ | - | `/v1/models` |
| Chat Completions | ❌ | ❌ | - |
| Responses API | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Chat Completions, Responses API, Text Completions, and Embeddings are not supported by ElevenLabs (audio-focused provider). These return `UnsupportedOperationError`.

  **Note**: ElevenLabs also supports a "Speech with Timestamps" endpoint at `/v1/text-to-speech/{voice_id}/with-timestamps` (non-streaming only) for enhanced timestamp information.
</Note>

## Setup & Configuration

Configure ElevenLabs as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-elevenlabs.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=7bf57da2838305ce96a5f0c8eb2166f7" alt="ElevenLabs provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-elevenlabs.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **ElevenLabs** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **ElevenLabs**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.ELEVENLABS_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "elevenlabs": {
          "keys": [
            {
              "name": "elevenlabs-key-1",
              "value": "env.ELEVENLABS_API_KEY",
              "models": [
                "*"
              ],
              "weight": 1.0
            }
          ]
        }
      }
    }
    ```
  </Tab>

  <Tab title="API">
    Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.Elevenlabs:
        return []schemas.Key{{
            Name:   "elevenlabs-key-1",
            Value:  *schemas.NewSecretVar("env.ELEVENLABS_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

For text-to-speech calls, the Bifrost `model` is the ElevenLabs voice ID unless you pass a provider-specific voice override in the request.

***

## 1. Speech (Text-to-Speech)

## Core Parameters

| Parameter | Mapping | Notes |
| - | - | - |
| `input.input` | `text` | The text to convert to speech (required) |
| `model` | `model_id` | Model identifier (e.g., `"eleven_multilingual_v2"`) |
| `response_format` | Query param `output_format` | Speech format (see [Response Format](#response-format)) |
