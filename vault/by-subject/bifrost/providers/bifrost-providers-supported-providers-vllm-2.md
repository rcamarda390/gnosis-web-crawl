---
title: "vLLM: Setup & Configuration (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vllm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use vLLM: Setup & Configuration (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-vllm", "bifrost-providers-supported-providers-vllm-3"]
---

# vLLM

> Source: https://docs.getbifrost.ai/providers/supported-providers/vllm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use vLLM: Setup & Configuration (cont. 1).

## Setup & Configuration (cont. 1)

  <Tab title="API">
    Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.VLLM:
        return []schemas.Key{{
            Name:   "vllm-local",
            Value:  *schemas.NewSecretVar(""),
            Models: []string{"meta-llama/Llama-3.2-1B-Instruct"},
            Weight: 1.0,
            VLLMKeyConfig: &schemas.VLLMKeyConfig{
                URL:       *schemas.NewSecretVar("http://localhost:8000"),
                ModelName: "meta-llama/Llama-3.2-1B-Instruct",
            },
            UseAnthropicEndpoints: schemas.Ptr(false),
        }}, nil
    ```
  </Tab>
</Tabs>

***

## Endpoint Mode

`use_anthropic_endpoints` affects only Chat Completions and the Responses API:

* **Key-level** - Sets the default for requests using that key.
* **Alias-level** - Overrides the key-level value for a specific model alias.
* **Default** - `false`; requests use vLLM's OpenAI-compatible endpoints.

The alias-level setting takes precedence when both are present. Count Tokens always uses `/v1/messages/count_tokens`, regardless of this setting.

<Note>
  Authentication remains `Authorization: Bearer <key>` in both modes. Bifrost omits the header when the key value is empty.
</Note>

### Server tool support

Anthropic's server and client tools (`web_search`, `web_fetch`, `code_execution`, `computer`, `bash`, `memory`, `text_editor`, `tool_search`, `mcp_toolset`) run on Anthropic-operated infrastructure, so a self-hosted vLLM server does not implement them. Bifrost drops them from the request rather than forwarding a tool the server will reject. Your own function tools are never affected.

This matters most for clients that enable a built-in web search by default, which would otherwise fail every request.

***

## Getting started

1. Run a vLLM server (Docker or pip). Example with Docker:
   ```bash theme={null}
   docker run --gpus all -p 8000:8000 vllm/vllm-openai:latest --model meta-llama/Llama-3.2-1B-Instruct
   ```
2. Verify the server:
   ```bash theme={null}
   curl http://localhost:8000/v1/models
   ```
3. Use Bifrost with model prefix `vllm/<model_id>` (e.g. `vllm/meta-llama/Llama-3.2-1B-Instruct`).

***

## 1. Chat Completions

By default, vLLM supports standard OpenAI chat completion parameters on `/v1/chat/completions`. For the full parameter reference, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions). Message types, tools, extra parameters, and streaming follow the shared OpenAI-compatible behavior.

With `use_anthropic_endpoints: true`, Bifrost builds an Anthropic Messages request and sends it to `/v1/messages`. For request conversion behavior, see [Anthropic Chat Completions](/providers/supported-providers/anthropic#1-chat-completions).

***

## 2. Responses API

Bifrost uses vLLM's native Responses endpoint by default for both non-streaming and streaming requests:

```
BifrostResponsesRequest
  → OpenAI Responses request
  → POST /v1/responses
  → ToBifrostResponsesResponse()
```

With `use_anthropic_endpoints: true`, Bifrost instead converts the request to Anthropic Messages format, sends it to `/v1/messages`, and converts the result to a Bifrost Responses response.

<Warning>
  Bifrost does not automatically retry Responses requests through `/v1/chat/completions`. An older vLLM deployment without `/v1/responses` must be upgraded, or configured with `use_anthropic_endpoints: true` if it exposes `/v1/messages`.
</Warning>

***

## 3. Text Completions

| Parameter | Mapping |
| - | - |
| `prompt` | Sent as-is |
| `max_tokens` | max\_tokens |
| `temperature` | temperature |
| `top_p` | top\_p |
| `stop` | stop sequences |

***

## 4. Embeddings

vLLM supports `/v1/embeddings`. Use model IDs exposed by your vLLM server (e.g. `BAAI/bge-m3`).

***

## 5. List Models

Lists models from your vLLM instance via `/v1/models`. Available models depend on what is loaded on the server.

***
