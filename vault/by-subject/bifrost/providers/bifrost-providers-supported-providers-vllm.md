---
title: "vLLM"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vllm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use vLLM."
relates_to: ["bifrost-providers-supported-providers-vllm-2"]
---

# vLLM

> Source: https://docs.getbifrost.ai/providers/supported-providers/vllm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use vLLM.

> vLLM API guide - OpenAI- and Anthropic-compatible self-hosted inference, native Responses, chat, embeddings, rerank, transcription, and streaming

## Overview

vLLM is a self-hosted inference provider with OpenAI- and Anthropic-compatible API surfaces. Bifrost uses the OpenAI-compatible endpoints by default and can route Chat Completions and Responses requests through vLLM's Anthropic-compatible Messages endpoint per key or model alias. Key characteristics:

* **Native Responses API** - Bifrost sends Responses requests directly to `/v1/responses`; it does not translate them to Chat Completions
* **Optional Anthropic-compatible mode** - Set `use_anthropic_endpoints` to route Chat Completions and Responses through `/v1/messages`
* **OpenAI compatibility** - Chat and text completions, embeddings, rerank, transcription, and streaming
* **Self-hosted** - Typically runs at `http://localhost:8000` or your own server
* **Optional authentication** - API key often omitted for local instances

### Supported Operations

| Operation | Non-Streaming | Streaming | Default endpoint | `use_anthropic_endpoints: true` |
| - | - | - | - | - |
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` | `/v1/messages` |
| Responses API | ✅ | ✅ | `/v1/responses` | `/v1/messages` |
| Text Completions | ✅ | ✅ | `/v1/completions` | Unchanged |
| Embeddings | ✅ | - | `/v1/embeddings` | Unchanged |
| Rerank | ✅ | - | `/v1/rerank` (fallback: `/rerank`) | Unchanged |
| Transcriptions (STT) | ✅ | ✅ | `/v1/audio/transcriptions` | Unchanged |
| Count Tokens | ✅ | - | `/v1/messages/count_tokens` | Same endpoint |
| List Models | ✅ | - | `/v1/models` | Unchanged |
| Image operations | ❌ | ❌ | - | - |
| Speech (TTS) | ❌ | ❌ | - | - |
| OCR | ❌ | - | - | - |
| Video operations | ❌ | - | - | - |
| Files, Batch, Containers, Compaction, Passthrough | ❌ | ❌ | - | - |

<Note>
  **Unsupported Operations** (❌) return `UnsupportedOperationError`. Upstream capabilities vary by vLLM version and loaded model; in particular, the server must expose the selected OpenAI- or Anthropic-compatible endpoint.
</Note>

***

## Setup & Configuration

Configure vLLM as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-vllm.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=14a6d5c6895269121eb3ffe1dec89ad2" alt="vLLM provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-vllm.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **vLLM** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **vLLM**.
    2. Click **Add New Model** or edit an existing key.
    3. Set a name for your key.
    4. Leave **API Key** blank for local servers. If your endpoint requires auth, paste a bearer token directly or use an environment variable.
    5. Set **vLLM URL** to `http://localhost:8000` and **Model Name** to the exact model loaded by the server.
    6. Leave **Use Anthropic Endpoints** off to use vLLM's OpenAI-compatible endpoints. Enable it only when the server exposes `/v1/messages` and you want Chat Completions and Responses routed through that endpoint.
    7. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    8. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "vllm": {
          "keys": [
            {
              "name": "vllm-local",
              "value": "",
              "models": [
                "meta-llama/Llama-3.2-1B-Instruct"
              ],
              "weight": 1.0,
              "vllm_key_config": {
                "url": "http://localhost:8000",
                "model_name": "meta-llama/Llama-3.2-1B-Instruct"
              },
              "use_anthropic_endpoints": false
            }
          ]
        }
      }
    }
    ```
  </Tab>
