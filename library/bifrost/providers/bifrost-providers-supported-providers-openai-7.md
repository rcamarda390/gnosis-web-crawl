---
title: "OpenAI: Cancel Response"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: Cancel Response."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-8.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: Cancel Response.

## Cancel Response

POST /v1/responses/{response_id}/cancel - Cancel an in-flight response ([docs](https://platform.openai.com/docs/api-reference/responses/cancel)). Only responses created with background: true can be cancelled.

Response: The full response object, same shape as POST /v1/responses.

## List Input Items

GET /v1/responses/{response_id}/input_items - List the input items of a response ([docs](https://platform.openai.com/docs/api-reference/responses/input-items))

Query Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| after | string | ❌ | Pagination cursor (item ID to list items after) |
| include | array | ❌ | Additional fields to include (repeat the parameter for multiple values) |
| limit | int | ❌ | Results per page |
| order | string | ❌ | asc or desc |

Response: [BifrostResponsesInputItemsResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L134) with object: "list", data (array of input items), has_more, first_id, last_id. Cursor-based pagination with has_more flag.

## 3. Text Completions (Legacy)

> [!WARNING]
>
> Text Completions is a legacy API. Use Chat Completions for new implementations.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| prompt | string/array | ✅ | Completion prompt(s) |
| max_tokens | int | ❌ | Maximum output tokens |
| temperature | float | ❌ | Sampling temperature |
| top_p | float | ❌ | Nucleus sampling |
| stop | string/array | ❌ | Stop sequences |
| user | string | ❌ | Truncated to 64 chars |

* Array prompts generate multiple completions. Finish reasons: stop or length. Streaming uses SSE format. stream_options: { include_usage: true } is set by default for streaming calls.
* user field is truncated to 64 characters or set to nil if it exceeds the limit.

## 4. Embeddings

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| input | string/[array](https://github.com/maximhq/bifrost/blob/main/core/schemas/embedding.go#L12) | ✅ | Text(s) to embed ([docs](https://platform.openai.com/docs/api-reference/embeddings/create#embeddings-create-input)) |
| encoding_format | string | ❌ | float or base64 |
| dimensions | int | ❌ | Output embedding dimensions |
| user | string | ❌ | NOT truncated (unlike chat/text) |

* No streaming support. Returns [embedding](https://github.com/maximhq/bifrost/blob/main/core/schemas/embedding.go#L30) array with usage counts.

## 5. Speech (Text-to-Speech)

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | tts-1 or tts-1-hd |
| input | string | ✅ | Text to convert to speech |
| voice | string | ✅ | alloy, echo, fable, onyx, nova, shimmer |
| response_format | string | ❌ | mp3, opus, aac, flac, wav, pcm |
| speed | float | ❌ | 0.25 to 4.0 (default 1.0) |

* Returns raw binary audio. Streaming supported in SSE format (base64 chunks), but not all models support streaming. stream_options: { include_usage: true } is set by default for streaming calls.

## 6. Transcriptions (Speech-to-Text)

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| file | binary | ✅ | Audio file (multipart form-data) |
| model | string | ✅ | whisper-1 |
| language | string | ❌ | ISO-639-1 language code |
| prompt | string | ❌ | Optional prompt for context |
| temperature | float | ❌ | Sampling temperature |
| response_format | string | ❌ | json, text, srt, vtt, verbose\_json |

* Supported audio formats: mp3, mp4, mpeg, mpga, m4a, wav, webm
* Response: Includes text, task, language, duration, and optionally word-level timing. Streaming supported in SSE format. stream_options: { include_usage: true } is set by default for streaming calls.
