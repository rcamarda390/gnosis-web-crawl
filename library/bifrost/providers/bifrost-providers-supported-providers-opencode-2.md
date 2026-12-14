---
title: "OpenCode: 1. Chat Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/opencode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenCode: 1. Chat Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-opencode.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-opencode-3.md
---

# OpenCode

> Source: https://docs.getbifrost.ai/providers/supported-providers/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenCode: 1. Chat Completions.

## 1. Chat Completions

OpenCode Zen and Go use standard OpenAI Chat Completions format. For full parameter reference and behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

## Request Parameters

All standard OpenAI chat completion parameters are supported, including:

* model — Model ID (e.g., deepseek-v4-flash, gpt-5.5, claude-sonnet-4-6)
* messages — Standard message array with role and content
* max_tokens — Maximum output tokens
* temperature, top_p, frequency_penalty, presence_penalty
* stream — Enable SSE streaming
* tools, tool_choice — Function calling support
* reasoning_effort — Control reasoning depth ("none", "minimal", "low", "medium", "high", "max")

> [!NOTE]
>
> Provider-specific parameters: Not all parameters are forwarded to the underlying model. Bifrost applies standard OpenAI normalization through the OpenAI-compatible handler. Model-specific features (e.g., thinking mode, prompt caching) depend on the underlying provider serving the model.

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
| usage.prompt_tokens | Input tokens consumed |
| usage.completion_tokens | Output tokens generated |
| usage.total_tokens | Total tokens for the request |
| usage.prompt_tokens_details.cached_tokens | Tokens served from cache (if caching is active) |
| usage.completion_tokens_details.reasoning_tokens | Tokens consumed for reasoning/thinking |

Cache tracking depends on the underlying model. Some providers report prompt_cache_hit_tokens and prompt_cache_miss_tokens fields. Bifrost maps these into the standard cached_tokens field for pricing calculations.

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
| AuthError | 401 | Invalid or missing API key |
| ModelError | 400/404 | Requested model is not available |
| insufficient_quota | 429 | Quota exceeded |
| server_error | 5xx | Internal server error |
| context_length_exceeded | 400/413 | Input exceeds model context window |

## 2. Responses API

The Responses API is converted internally to Chat Completions:

```go theme={null}
// Responses request → Chat request conversion
request.ToChatRequest() → ChatCompletion → ToBifrostResponsesResponse()
```

Same parameter mapping and message conversion as Chat Completions.

## 3. List Models

OpenCode's model listing endpoint returns the available models for your gateway tier. Model IDs are prefixed with the provider key in Bifrost (e.g., opencode-go/deepseek-v4-flash).

Zen typically exposes 50+ models across all supported providers. Go exposes a curated subset focused on coding agent performance. Available models are discovered automatically at startup via the /v1/models endpoint.
