---
title: "Cerebras"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cerebras.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cerebras."
relates_to: ["bifrost-providers-supported-providers-cerebras-2"]
---

# Cerebras

> Source: https://docs.getbifrost.ai/providers/supported-providers/cerebras.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cerebras.

> Cerebras API conversion guide - OpenAI-compatible format, full feature support, streaming, tool calling, and parameter handling

## Overview

Cerebras is a **fully OpenAI-compatible provider** leveraging the complete set of OpenAI API features. Bifrost delegates all functionality to the OpenAI provider implementation with standard parameter filtering. Key characteristics:

* **Complete OpenAI compatibility** - All chat, text, and streaming features supported
* **Full tool calling** - Function definitions and parallel tool execution
* **Streaming support** - Server-Sent Events with token usage tracking
* **Parameter preservation** - Passes through all standard OpenAI parameters
* **Responses API** - Full support with format conversion

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` |
| Responses API | ✅ | ✅ | `/v1/chat/completions` |
| Text Completions | ✅ | ✅ | `/v1/completions` |
| List Models | ✅ | - | `/v1/models` |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Embeddings, Image Generation, Speech, Transcriptions, Files, and Batch are not supported by the upstream Cerebras API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Cerebras as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-cerebras.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=fbded387d35503b03ad28445e1adb07b" alt="Cerebras provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-cerebras.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Cerebras** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Cerebras**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.CEREBRAS_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "cerebras": {
          "keys": [
            {
              "name": "cerebras-key-1",
              "value": "env.CEREBRAS_API_KEY",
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
    case schemas.Cerebras:
        return []schemas.Key{{
            Name:   "cerebras-key-1",
            Value:  *schemas.NewSecretVar("env.CEREBRAS_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions
