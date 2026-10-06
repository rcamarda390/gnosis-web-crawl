---
title: "OpenCode: Choosing a Gateway (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/opencode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenCode: Choosing a Gateway (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-opencode", "bifrost-providers-supported-providers-opencode-3"]
---

# OpenCode

> Source: https://docs.getbifrost.ai/providers/supported-providers/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenCode: Choosing a Gateway (cont. 1).

## Choosing a Gateway (cont. 1)

  <Tab title="Go SDK">
    For OpenCode Zen:

    ```go theme={null}
    case schemas.OpencodeZen:
        return []schemas.Key{{
            Name:   "zen-key-1",
            Value:  *schemas.NewSecretVar("env.OPENCODE_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```

    For OpenCode Go:

    ```go theme={null}
    case schemas.OpencodeGo:
        return []schemas.Key{{
            Name:   "go-key-1",
            Value:  *schemas.NewSecretVar("env.OPENCODE_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## 1. Chat Completions

OpenCode Zen and Go use standard OpenAI Chat Completions format. For full parameter reference and behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

## Request Parameters

All standard OpenAI chat completion parameters are supported, including:

* `model` — Model ID (e.g., `deepseek-v4-flash`, `gpt-5.5`, `claude-sonnet-4-6`)
* `messages` — Standard message array with `role` and `content`
* `max_tokens` — Maximum output tokens
* `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`
* `stream` — Enable SSE streaming
* `tools`, `tool_choice` — Function calling support
* `reasoning_effort` — Control reasoning depth (`"none"`, `"minimal"`, `"low"`, `"medium"`, `"high"`, `"max"`)

<Note>
  **Provider-specific parameters**: Not all parameters are forwarded to the underlying model. Bifrost applies standard OpenAI normalization through the OpenAI-compatible handler. Model-specific features (e.g., thinking mode, prompt caching) depend on the underlying provider serving the model.
</Note>

## Responses

All chat models return standard OpenAI response format:

```json theme={null}
{
  "id": "chatcmpl-...",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Paris is the capital of France.",
        "reasoning": "The user asked about the capital of France...",
        "reasoning_details": [
          {
            "index": 0,
            "type": "reasoning.text",
            "text": "The user asked about the capital of France..."
          }
        ]
      }
    }
  ],
  "usage": {
    "prompt_tokens": 117,
    "completion_tokens": 42,
    "total_tokens": 159,
    "prompt_tokens_details": {
      "cached_tokens": 0
    },
    "completion_tokens_details": {
      "reasoning_tokens": 39
    }
  }
}
```

## Usage & Token Tracking

OpenCode returns comprehensive token usage data:

| Field | Description |
| - | - |
| `usage.prompt_tokens` | Input tokens consumed |
| `usage.completion_tokens` | Output tokens generated |
| `usage.total_tokens` | Total tokens for the request |
| `usage.prompt_tokens_details.cached_tokens` | Tokens served from cache (if caching is active) |
| `usage.completion_tokens_details.reasoning_tokens` | Tokens consumed for reasoning/thinking |

Cache tracking depends on the underlying model. Some providers report `prompt_cache_hit_tokens` and `prompt_cache_miss_tokens` fields. Bifrost maps these into the standard `cached_tokens` field for pricing calculations.

## Error Format

OpenCode uses a custom error format that differs from standard OpenAI errors:

```json theme={null}
{
  "type": "error",
  "error": {
    "type": "AuthError",
    "message": "Invalid API key."
  }
}
```

Bifrost's custom error converter parses this format transparently. Error types include:

| Error Type | HTTP Status | Description |
| - | - | - |
| `AuthError` | 401 | Invalid or missing API key |
| `ModelError` | 400/404 | Requested model is not available |
| `insufficient_quota` | 429 | Quota exceeded |
| `server_error` | 5xx | Internal server error |
| `context_length_exceeded` | 400/413 | Input exceeds model context window |

***

## 2. Responses API

The Responses API is converted internally to Chat Completions:

```go theme={null}
// Responses request → Chat request conversion
request.ToChatRequest() → ChatCompletion → ToBifrostResponsesResponse()
```

Same parameter mapping and message conversion as Chat Completions.

***
