---
title: "Wafer"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/wafer.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Wafer."
relates_to: ["bifrost-providers-supported-providers-wafer-2"]
---

# Wafer

> Source: https://docs.getbifrost.ai/providers/supported-providers/wafer.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wafer.

> Wafer AI conversion guide - OpenAI-compatible chat, streaming, tool calling, reasoning, text completions, and file uploads referenced by ID

## Overview

Wafer is an **OpenAI-compatible provider** with a dedicated Bifrost provider implementation. Bifrost uses the shared OpenAI-compatible request and response converters, while preserving Wafer-specific extra parameters. Key characteristics:

* **OpenAI-compatible chat** - Chat Completions use `/chat/completions`
* **Streaming support** - Server-Sent Events for chat and text completions
* **Tool calling** - Function tools are passed through using the OpenAI-compatible schema
* **Reasoning support** - Reasoning models return reasoning via `reasoning_content`
* **Responses API** - Supported by converting Responses requests to Chat Completions internally
* **Text completions** - Text completions use Wafer's `/completions` endpoint
* **File uploads** - Upload media once and reference it by `file_id` in chat requests

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/chat/completions` |
| Responses API | ✅ | ✅ | `/chat/completions` |
| Text Completions | ✅ | ✅ | `/completions` |
| List Models | ✅ | - | `/models` |
| File Upload | ✅ | - | `/files` |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

## Setup & Configuration

Configure Wafer as a provider.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Models** > **Model Providers**. Look for **Wafer** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Wafer**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.WAFER_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. To upload files, enable **Use for Batch APIs** on the key (this flag also gates file operations).
    7. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "wafer": {
          "keys": [
            {
              "name": "wafer-key-1",
              "value": "env.WAFER_API_KEY",
              "models": [
                "*"
              ],
              "weight": 1.0,
              "use_for_batch_api": true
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
    case schemas.Wafer:
        return []schemas.Key{{
            Name:           "wafer-key-1",
            Value:          *schemas.NewSecretVar("env.WAFER_API_KEY"),
            Models:         []string{"*"},
            Weight:         1.0,
            UseForBatchAPI: bifrost.Ptr(true),
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions
