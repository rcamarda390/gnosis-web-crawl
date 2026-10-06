---
title: "Perplexity"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Perplexity."
relates_to: ["bifrost-providers-supported-providers-perplexity-2"]
---

# Perplexity

> Source: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Perplexity.

> Perplexity API conversion guide - OpenAI-compatible with web search integration, parameter mapping, and reasoning support

## Overview

Perplexity is an OpenAI-compatible API with built-in web search capabilities and reasoning support. Bifrost performs conversions including:

* **OpenAI-compatible base** - Uses OpenAI's chat format as foundation
* **Web search parameters** - Search mode, domain filters, recency filters, and location-based search
* **Reasoning effort mapping** - `reasoning.effort` mapped to Perplexity's `reasoning_effort` with special handling for "minimal"
* **Search results inclusion** - Citations, search results, and videos included in response
* **Special usage tracking** - Citation tokens, search queries, and reasoning tokens tracked separately

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/chat/completions` |
| Responses API | ✅ | ✅ | `/chat/completions` |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |
| List Models | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Text Completions, Embeddings, Image Generation, Speech, Transcriptions, Files, Batch, and List Models are not supported by the upstream Perplexity API. These return `UnsupportedOperationError`.
</Note>

## Setup & Configuration

Configure Perplexity as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-perplexity.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=6149be342d166ac8eb6bcafeb2c19db2" alt="Perplexity provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-perplexity.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Perplexity** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Perplexity**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.PERPLEXITY_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "perplexity": {
          "keys": [
            {
              "name": "perplexity-key-1",
              "value": "env.PERPLEXITY_API_KEY",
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
    case schemas.Perplexity:
        return []schemas.Key{{
            Name:   "perplexity-key-1",
            Value:  *schemas.NewSecretVar("env.PERPLEXITY_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions

## Request Parameters

Perplexity supports most OpenAI chat completion parameters. For standard parameter reference, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

## Perplexity-Specific Constraints

* **No function calling**: `tools` and `tool_choice` are silently dropped
* **Dropped parameters**: `stop`, `logit_bias`, `logprobs`, `top_logprobs`, `seed`, `parallel_tool_calls`, `service_tier`
* **Reasoning**: Uses `reasoning_effort` instead of `reasoning` object (see [Reasoning & Effort](#reasoning--effort))
