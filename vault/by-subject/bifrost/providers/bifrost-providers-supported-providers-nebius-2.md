---
title: "Nebius: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/nebius.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Nebius: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-nebius", "bifrost-providers-supported-providers-nebius-3"]
---

# Nebius

> Source: https://docs.getbifrost.ai/providers/supported-providers/nebius.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Nebius: Request Parameters.

## Request Parameters

Nebius supports all standard OpenAI chat completion parameters. For full parameter reference and behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

### Nebius-Specific Parameters

**ai\_project\_id (Optional):**

Nebius allows specifying a project ID for resource organization:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "nebius/model-name",
        "messages": [...],
        "ai_project_id": "project-123"
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    request := &schemas.BifrostChatRequest{
        Model: "model-name",
        Input: messages,
        Params: &schemas.ChatParameters{
            ExtraParams: map[string]interface{}{
                "ai_project_id": "project-123",
            },
        },
    }
    ```
  </Tab>
</Tabs>

The `ai_project_id` is appended as a query parameter to the request URL.

### Filtered Parameters

Removed for Nebius compatibility:

* `prompt_cache_key` - Not supported
* `verbosity` - Anthropic-specific
* `store` - Not supported
* `service_tier` - Not supported

Nebius supports all standard OpenAI message types, tools, responses, and streaming formats. For details on message handling, tool conversion, responses, and streaming, refer to [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

***

## 2. Responses API

Converted internally to Chat Completions:

```
ResponsesRequest → ChatRequest → ChatCompletion → ResponsesResponse
```

Same parameter support and message handling as Chat Completions. Supports ai\_project\_id via extra\_params.

***

## 3. Text Completions

Nebius supports legacy text completion format:

| Parameter | Mapping |
| - | - |
| `prompt` | Direct pass-through |
| `max_tokens` | max\_tokens |
| `temperature`, `top_p` | Direct pass-through |
| `stop` | Stop sequences |
| `frequency_penalty`, `presence_penalty` | Penalty parameters |

***

## 4. Embeddings

Nebius supports text embeddings:

| Parameter | Notes |
| - | - |
| `input` | Text or array of texts |
| `model` | Embedding model name |
| `encoding_format` | "float" or "base64" |
| `dimensions` | Custom output dimensions (optional) |

Response returns embedding vectors with usage information.

***
