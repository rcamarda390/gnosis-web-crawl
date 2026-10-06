---
title: "Groq: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/groq.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Groq: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-groq"]
---

# Groq

> Source: https://docs.getbifrost.ai/providers/supported-providers/groq.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Groq: Request Parameters.

## Request Parameters

Groq supports all standard OpenAI chat completion parameters. For full parameter reference and behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

### Dropped Parameters

These parameters are silently removed before sending to Groq:

* `prompt_cache_key` - Not supported
* `verbosity` - Anthropic-specific
* `store` - Not supported
* `service_tier` - Not supported

### Reasoning Parameter

Groq supports reasoning via the standard `reasoning_effort` field:

```json theme={null}
// Request with reasoning
{
  "model": "llama-3.3-70b-versatile",
  "messages": [...],
  "reasoning_effort": "high"
}
```

Bifrost converts from the internal `Reasoning` structure to `reasoning_effort` string.

## Message Conversion

Groq uses OpenAI message format with the following content type limitations:

**Content Types Supported:**

* ✅ Text content (strings)
* ❌ Images (neither URL nor base64)
* ❌ Audio input
* ❌ Files

For all other message handling, tools, responses, and streaming formats, refer to [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

***

## 2. Responses API

The Responses API is converted internally to Chat Completions:

```go theme={null}
// Responses request → Chat request conversion
request.ToChatRequest() → ChatCompletion → ToBifrostResponsesResponse()
```

Same parameter mapping and message conversion as Chat Completions. Response format differs slightly with `output` items instead of `message` content.

***

## 3. Text Completions (Litellm Fallback)

<Warning>
  Text Completions are **not natively supported** by Groq. Support is only available when the `x-litellm-fallback` context flag is set.
</Warning>

When enabled, text completion requests are converted to chat completions:

```go theme={null}
// Text completion → Chat completion conversion
1. Wrap prompt in chat message
2. Call ChatCompletion
3. Extract text from response
4. Format as TextCompletionResponse
```

**Limitations:**

* Uses chat API (different from native text completion)
* Single choice only (n=1)
* Streaming not available

***

## 4. List Models

Groq's model listing endpoint returns available models with their context lengths and capabilities.

***

## Unsupported Features

| Feature | Reason |
| - | - |
| Image URLs | Groq doesn't support image inputs |
| Image Base64 | Groq doesn't support image inputs |
| Multiple Images | Groq doesn't support image inputs |
| Embedding | Not offered by Groq API |
| Speech/TTS | Not offered by Groq API |
| Transcription/STT | Not offered by Groq API |
| Batch Operations | Not offered by Groq API |
| File Management | Not offered by Groq API |

***

## Caveats

<Accordion title="User Field Size Limit">
  **Severity**: Low
  **Behavior**: User field > 64 characters is silently dropped
  **Impact**: Longer user identifiers are lost
  **Code**: SanitizeUserField enforces 64-char max
</Accordion>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
