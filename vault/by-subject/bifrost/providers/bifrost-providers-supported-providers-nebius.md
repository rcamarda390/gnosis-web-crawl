---
title: "Nebius"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/nebius.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Nebius."
relates_to: ["bifrost-providers-supported-providers-nebius-2"]
---

# Nebius

> Source: https://docs.getbifrost.ai/providers/supported-providers/nebius.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Nebius.

> Nebius API conversion guide - OpenAI-compatible format, parameter handling, streaming, embeddings, and special features

## Overview

Nebius is an **OpenAI-compatible provider** offering comprehensive API support. Bifrost delegates to the OpenAI implementation with standard parameter filtering. Key features:

* **Full OpenAI compatibility** - Chat, text completion, embeddings, and responses
* **Streaming support** - Server-Sent Events with delta-based updates
* **AI Project ID** - Nebius-specific project identifier support
* **Tool calling** - Complete function definition and execution
* **Parameter filtering** - Removes unsupported OpenAI-specific fields

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` |
| Responses API | ✅ | ✅ | `/v1/chat/completions` |
| Text Completions | ✅ | ✅ | `/v1/completions` |
| Embeddings | ✅ | - | `/v1/embeddings` |
| Image Generation | ✅ | - | `/v1/images/generations` |
| List Models | ✅ | - | `/v1/models` |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Speech, Transcriptions, Files, and Batch are not supported by the upstream Nebius API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Nebius as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-nebius.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=dae30c352974379f2ca16e2671231d3d" alt="Nebius provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-nebius.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Nebius** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Nebius**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.NEBIUS_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "nebius": {
          "keys": [
            {
              "name": "nebius-key-1",
              "value": "env.NEBIUS_API_KEY",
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
    case schemas.Nebius:
        return []schemas.Key{{
            Name:   "nebius-key-1",
            Value:  *schemas.NewSecretVar("env.NEBIUS_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions
