---
title: "Anthropic"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Anthropic."
relates_to: ["bifrost-providers-supported-providers-anthropic-2"]
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Anthropic.

> Anthropic API conversion guide - structural differences, message handling, thinking/reasoning, and tool conversion

## Overview

Anthropic has significant structural differences from OpenAI's format. Bifrost performs extensive conversion including:

* **System message extraction** - Removed from messages array, placed in separate `system` field
* **Tool message grouping** - Consecutive tool messages merged into single user message
* **Thinking block transformation** - `reasoning` parameters mapped to Anthropic's `thinking` structure
* **Parameter renaming** - e.g., `max_completion_tokens` → `max_tokens`, `stop` → `stop_sequences`
* **Content format conversion** - Images, files, and other content types adapted to Anthropic's schema

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/messages` |
| Responses API | ✅ | ✅ | `/v1/messages` |
| Text Completions | ✅ | ❌ | `/v1/complete` |
| Embeddings | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Files | ✅ | - | `/v1/files` |
| Batch | ✅ | - | `/v1/messages/batches` |
| List Models | ✅ | - | `/v1/models` |

<Note>
  **Unsupported Operations** (❌): Embeddings, Speech, Transcriptions, and Image Generation are not supported by the upstream Anthropic API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Anthropic as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-anthropic.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=fd8bb017384a834de5df9c7cedf3173e" alt="Anthropic provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-anthropic.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Anthropic** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Anthropic**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.ANTHROPIC_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "anthropic": {
          "keys": [
            {
              "name": "anthropic-key-1",
              "value": "env.ANTHROPIC_API_KEY",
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
    case schemas.Anthropic:
        return []schemas.Key{{
            Name:   "anthropic-key-1",
            Value:  *schemas.NewSecretVar("env.ANTHROPIC_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

Use `network_config.beta_header_overrides` when you need to override the default Anthropic beta-header support matrix for a provider.
