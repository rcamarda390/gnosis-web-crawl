---
title: "Groq: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/groq.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Groq: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-groq.md
---

# Groq

> Source: https://docs.getbifrost.ai/providers/supported-providers/groq.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Groq: 2. Responses API.

## 2. Responses API

The Responses API is converted internally to Chat Completions:

```go theme={null}
// Responses request → Chat request conversion
request.ToChatRequest() → ChatCompletion → ToBifrostResponsesResponse()
```

Same parameter mapping and message conversion as Chat Completions. Response format differs slightly with output items instead of message content.

## 3. Text Completions (Litellm Fallback)

> [!WARNING]
>
> Text Completions are not natively supported by Groq. Support is only available when the x-litellm-fallback context flag is set.

When enabled, text completion requests are converted to chat completions:

```go theme={null}
// Text completion → Chat completion conversion
1. Wrap prompt in chat message
2. Call ChatCompletion
3. Extract text from response
4. Format as TextCompletionResponse
```

Limitations:

* Uses chat API (different from native text completion)
* Single choice only (n=1)
* Streaming not available

## 4. List Models

Groq's model listing endpoint returns available models with their context lengths and capabilities.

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

## Caveats

> [accordion] User Field Size Limit
>
> Severity: Low
> Behavior: User field > 64 characters is silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max
