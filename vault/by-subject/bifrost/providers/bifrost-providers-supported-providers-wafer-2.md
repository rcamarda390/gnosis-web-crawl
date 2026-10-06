---
title: "Wafer: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/wafer.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Wafer: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-wafer"]
---

# Wafer

> Source: https://docs.getbifrost.ai/providers/supported-providers/wafer.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wafer: Request Parameters.

## Request Parameters

Wafer supports OpenAI-compatible chat completion parameters. For the full parameter reference and message conversion behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

Bifrost serves every model Wafer exposes, for example `GLM-5.2`, `Kimi-K3`, and `DeepSeek-V4-Flash-0731-Fast`. Call [List Models](#4-list-models) for the current catalog.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "wafer/GLM-5.2",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### Reasoning Parameter

Wafer delegates through `ToOpenAIChatRequest` with provider-specific compatibility handling. Reasoning models return reasoning content via `reasoning_content`.

Assistant-message `reasoning` details are stripped before sending follow-up messages because Wafer rejects `reasoning_details` in assistant messages.

### Extra Parameters

Wafer enables passthrough extra parameters for chat and text completion requests. Provider-specific options can be sent through `extra_params` without being dropped by Bifrost.

<Note>
  Wafer **fails fast** on unsupported parameters, returning an error rather than silently ignoring them. Bifrost filters OpenAI-specific parameters before forwarding to avoid these rejections.
</Note>

***

## 2. Responses API

Bifrost converts Responses API format to Chat Completions internally, then converts the response back:

```
BifrostResponsesRequest
  → ToChatRequest()
  → ChatCompletion
  → ToBifrostResponsesResponse()
```

Same parameter support as Chat Completions with response format differences (output items instead of message content). Streaming Responses requests are also routed through Chat Completions streaming.

***

## 3. Text Completions

Wafer supports text completions through `/completions`:

| Parameter | Mapping |
| - | - |
| `prompt` | Sent as-is |
| `max_tokens` | max\_tokens |
| `temperature` | temperature |
| `top_p` | top\_p |
| `stop` | stop sequences |
| `extra_params` | Passed through to Wafer |

Response returns `choices[].text` with completion text. Streaming text completions use Wafer's OpenAI-compatible SSE format on `/completions`.

***

## 4. List Models

Lists available models from Wafer through `/models`.

***

## 5. File Upload

Upload a file once and reference it by `file_id` in later chat requests, avoiding per-request body size limits. Wafer accepts **raw file bytes** with metadata in HTTP headers (not a multipart form):

* `Content-Type` - the file's MIME type (required; validated against the purpose)
* `X-Wafer-Purpose` - `vision`, `document`, or `video` (required)
* `X-Wafer-Filename` - optional label

Uploads go to `/files` and return a `file_id`. Files expire after 30 days.

<Note>
  File operations reuse the batch key filter: only keys with **Use for Batch APIs** enabled are eligible. Enable it on at least one Wafer key, or uploads fail with `no config found for batch apis`.
</Note>

## Referencing a file in a chat completion

Reference an uploaded image by nesting its `file_id` inside `image_url` (in place of `url`):

```json theme={null}
{
  "type": "image_url",
  "image_url": { "file_id": "file_8a3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e" }
}
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
