---
title: "Cohere"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cohere.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cohere."
relates_to: ["bifrost-providers-supported-providers-cohere-2"]
---

# Cohere

> Source: https://docs.getbifrost.ai/providers/supported-providers/cohere.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cohere.

> Cohere API conversion guide - parameter mapping, message handling, reasoning/thinking, and tool conversion

## Overview

Cohere has a different API structure from OpenAI's format. Bifrost performs conversions including:

* **Parameter renaming** - e.g., `max_completion_tokens` → `max_tokens`, `top_p` → `p`, `stop` → `stop_sequences`
* **Message content conversion** - String and content block formats handled
* **Tool conversion** - Tool definitions and tool choice mapped to Cohere format
* **Thinking/Reasoning transformation** - `reasoning` parameters mapped to Cohere's `thinking` structure
* **Response format conversion** - JSON schema handling adapted to Cohere's format

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v2/chat` |
| Responses API | ✅ | ✅ | `/v2/chat` |
| Embeddings | ✅ | - | `/v2/embed` |
| List Models | ✅ | - | `/v1/models` |
| Text Completions | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Text Completions, Image Generation, Speech, Transcriptions, Files, and Batch are not supported by the upstream Cohere API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Cohere as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-cohere.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=33360fa4ce04bb6e55f61601852e4dfc" alt="Cohere provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-cohere.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Cohere** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Cohere**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.COHERE_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "cohere": {
          "keys": [
            {
              "name": "cohere-key-1",
              "value": "env.COHERE_API_KEY",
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
    case schemas.Cohere:
        return []schemas.Key{{
            Name:   "cohere-key-1",
            Value:  *schemas.NewSecretVar("env.COHERE_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions

## Parameter Mapping

| Parameter | Transformation |
| - | - |
| `max_completion_tokens` | Renamed to `max_tokens` |
| `temperature`, `top_p` → `p` | Direct pass-through for temperature; `top_p` renamed to `p` |
| `stop` | Renamed to `stop_sequences` |
| `frequency_penalty`, `presence_penalty` | Direct pass-through |
| `response_format` | Converted to structured format (see [Response Format](#response-format)) |
| `tools` | Schema structure adapted (see [Tool Conversion](#tool-conversion)) |
| `tool_choice` | Type mapped (see [Tool Conversion](#tool-conversion)) |
| `reasoning` | Mapped to `thinking` (see [Reasoning / Thinking](#reasoning--thinking)) |
| `user` | Via `extra_params` (not directly supported in Cohere v2 API) |
| `top_k` | Via `extra_params` (Cohere-specific) |

## Dropped Parameters

The following parameters are silently ignored: `logit_bias`, `logprobs`, `top_logprobs`, `seed`, `parallel_tool_calls`, `service_tier`
