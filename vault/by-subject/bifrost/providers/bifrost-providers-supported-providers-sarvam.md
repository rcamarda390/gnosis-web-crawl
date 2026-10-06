---
title: "Sarvam AI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Sarvam AI."
relates_to: ["bifrost-providers-supported-providers-sarvam-2"]
---

# Sarvam AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sarvam AI.

> Sarvam AI conversion guide - OpenAI-compatible chat plus Indic text-to-speech (Bulbul) and speech-to-text (Saaras/Saarika) with custom mapping

## Overview

Sarvam AI is a voice and LLM provider focused on Indian languages (10 Indic languages + English). Bifrost supports both its text and voice workloads:

* **OpenAI-compatible chat** - Chat completions delegate to the shared OpenAI implementation (base URL only differs)
* **Text-to-Speech (Bulbul)** - Custom mapping; Sarvam returns base64-encoded audio in a JSON `audios[]` array rather than raw binary
* **Speech-to-Text (Saaras/Saarika)** - Custom mapping; multipart upload with Sarvam-specific response fields (`transcript`, `timestamps`, `diarized_transcript`)
* **Dual authentication** - Chat uses `Authorization: Bearer`; voice endpoints use the `api-subscription-key` header

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` |
| Responses API | ✅ | ✅ | `/v1/chat/completions` |
| Speech (TTS) | ✅ | ✅ | `/text-to-speech`, `/text-to-speech/stream` |
| Transcription (STT) | ✅ | ❌ | `/speech-to-text` |
| List Models | ✅ | - | `/v1/models` |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Text Completions, Embeddings, Images, Files, Batch, and streaming transcription are not offered by the upstream Sarvam API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Sarvam AI as a provider. The same API key works for both chat and voice.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Models** > **Model Providers**. Look for **Sarvam AI** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Sarvam AI**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.SARVAM_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "sarvam": {
          "keys": [
            {
              "name": "sarvam-key-1",
              "value": "env.SARVAM_API_KEY",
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
    case schemas.Sarvam:
        return []schemas.Key{{
            Name:   "sarvam-key-1",
            Value:  *schemas.NewSecretVar("env.SARVAM_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions

Sarvam's chat completions endpoint is OpenAI-compatible, so Bifrost delegates to the shared OpenAI implementation. For full parameter reference, message handling, tool conversion, and streaming behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

Available chat models include `sarvam-30b` and `sarvam-105b`.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sarvam/sarvam-30b",
    "messages": [{"role": "user", "content": "Namaste!"}]
  }'
```

***

## 2. Responses API

Bifrost converts the Responses API format to Chat Completions internally, then converts the response back:

```
BifrostResponsesRequest
  → ToChatRequest()
  → ChatCompletion
  → ToBifrostResponsesResponse()
```

Same parameter support as Chat Completions with response format differences (output items instead of message content).

***
