---
title: "Mistral"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/mistral.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Mistral."
relates_to: ["bifrost-providers-supported-providers-mistral-2"]
---

# Mistral

> Source: https://docs.getbifrost.ai/providers/supported-providers/mistral.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Mistral.

> Mistral API conversion guide - parameter mapping, message handling, tool support, transcription, OCR, and streaming behavior

## Overview

Mistral is an **OpenAI-compatible provider** with custom compatibility handling for specific features. Bifrost converts requests to Mistral's expected format while supporting their unique API endpoints. Key characteristics:

* **OpenAI-compatible format** - Chat and streaming endpoints
* **Transcription API** - Native audio transcription support
* **OCR API** - Native document and image OCR support
* **Tool calling support** - Function definitions with string-based tool choice
* **Streaming support** - Server-Sent Events for chat and transcription
* **Parameter compatibility** - max\_completion\_tokens → max\_tokens conversion

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` |
| Responses API | ✅ | ✅ | `/v1/chat/completions` |
| Transcriptions (STT) | ✅ | ✅ | `/v1/audio/transcriptions` |
| OCR | ✅ | - | `/v1/ocr` |
| Embeddings | ✅ | - | `/v1/embeddings` |
| List Models | ✅ | - | `/v1/models` |
| Image Generation | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Text Completions, Speech (TTS), Files, and
  Batch are not supported by the upstream Mistral API. Image Generation is not
  currently supported by Bifrost's Mistral integration (Mistral API supports
  image generation, but Bifrost has not yet implemented this feature). These
  return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Mistral as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-mistral.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=cfe0ee11451d79476b8d048a0c7c73f1" alt="Mistral provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-mistral.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Mistral** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Mistral**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.MISTRAL_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "mistral": {
          "keys": [
            {
              "name": "mistral-key-1",
              "value": "env.MISTRAL_API_KEY",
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
    case schemas.Mistral:
        return []schemas.Key{{
            Name:   "mistral-key-1",
            Value:  *schemas.NewSecretVar("env.MISTRAL_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions
