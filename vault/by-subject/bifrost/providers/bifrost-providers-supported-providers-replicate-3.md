---
title: "Replicate: Model-Specific Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Replicate: Model-Specific Parameters."
relates_to: ["bifrost-providers-supported-providers-replicate", "bifrost-providers-supported-providers-replicate-2", "bifrost-providers-supported-providers-replicate-4"]
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Replicate: Model-Specific Parameters.

## Model-Specific Parameters

Use `extra_params` to pass model-specific parameters. These are **flattened into the input object**:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "replicate/meta/llama-2-7b-chat",
        "messages": [{"role": "user", "content": "Hello"}],
        "temperature": 0.7,
        "top_k": 50,
        "repetition_penalty": 1.1,
        "min_new_tokens": 10
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.Replicate,
        Model:    "meta/llama-2-7b-chat",
        Input:    messages,
        Params: &schemas.ChatParameters{
            Temperature: schemas.Ptr(0.7),
            ExtraParams: map[string]interface{}{
                "top_k": 50,
                "repetition_penalty": 1.1,
                "min_new_tokens": 10,
            },
        },
    })
    ```
  </Tab>
</Tabs>

<Warning>
  **Model Schema Discovery**: Each Replicate model has unique parameters. Check the model's documentation on replicate.com or use the OpenAPI schema from the model version to discover available parameters.
</Warning>

## Response Conversion

### Field Mapping

* **Output**:
  * String → `choices[0].message.content`
  * Array of strings → joined and mapped to `choices[0].message.content`
  * Object with `text` field → `text` value mapped to `choices[0].message.content`
* **Status**: `succeeded` → `finish_reason: "stop"`, `failed` → `finish_reason: "error"`
* **Metrics**: `input_token_count` → `prompt_tokens`, `output_token_count` → `completion_tokens`

### Example Response

```json theme={null}
{
  "id": "abc123",
  "model": "meta/llama-2-7b-chat",
  "object": "chat.completion",
  "created": 1234567890,
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Hello! How can I help you?"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 8,
    "total_tokens": 18
  }
}
```

## Streaming

Replicate streaming uses Server-Sent Events (SSE) with the following event types:

| Event Type | Description | Data Format |
| - | - | - |
| `output` | Content chunk | Plain text string |
| `done` | Completion | JSON: `{"reason": ""}` (empty = success) |
| `error` | Error occurred | JSON: `{"detail": "error message"}` |

**Streaming Flow:**

1. Bifrost sets `stream: true` in prediction input
2. Replicate returns `urls.stream` in initial response
3. Bifrost connects to stream URL and processes SSE events
4. `output` events → content deltas
5. `done` event → final chunk with `finish_reason`

**Done Event Reasons:**

* Empty or no reason = success (`finish_reason: "stop"`)
* `"canceled"` = prediction was canceled
* `"error"` = prediction failed

***

## 2. Responses API

The Responses API is converted internally to Chat Completions or native Replicate format depending on the model:

```go theme={null}
// Responses request → Replicate prediction conversion
ResponsesRequest → ReplicatePredictionRequest → ReplicatePredictionResponse → BifrostResponsesResponse
```

**Conversion Logic:**

1. **For OpenAI models with `gpt-5-structured`**: Uses native Responses format with `input_item_list`, `tools`, and `json_schema` support
2. **For all other models**: Converted to Chat Completions format using message conversion logic

Same parameter mapping and system prompt handling as [Chat Completions](#1-chat-completions).

## Response Format

Responses follow standard Responses API format with status mapping:

| Replicate Status | Responses Status |
| - | - |
| `succeeded` | `completed` |
| `failed` | `failed` |
| `canceled` | `cancelled` |
| `processing` | `in_progress` |
| `starting` | `queued` |

***
