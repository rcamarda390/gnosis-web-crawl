---
title: "OpenAI: Retrieve Response"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: Retrieve Response."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-5", "bifrost-providers-supported-providers-openai-7"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: Retrieve Response.

## Retrieve Response

GET `/v1/responses/{response_id}` - Retrieve a stored response ([docs](https://platform.openai.com/docs/api-reference/responses/get))

**Query Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `include` | array | ❌ | Additional fields to include (repeat the parameter for multiple values) |
| `starting_after` | int | ❌ | Sequence number of the event after which to start the response |
| `include_obfuscation` | bool | ❌ | Whether to include obfuscation on the response |
| `stream` | bool | ❌ | When `true`, replays the stored response as SSE events |

**Response:** The full response object, same shape as `POST /v1/responses`. With `stream=true`, the same SSE event stream as `POST /v1/responses` with `stream: true`.

## Delete Response

DELETE `/v1/responses/{response_id}` - Delete a stored response ([docs](https://platform.openai.com/docs/api-reference/responses/delete))

**Response:** [`BifrostResponsesDeleteResponse`](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L126) with `id`, `object`, and `deleted: true`.

## Cancel Response

POST `/v1/responses/{response_id}/cancel` - Cancel an in-flight response ([docs](https://platform.openai.com/docs/api-reference/responses/cancel)). Only responses created with `background: true` can be cancelled.

**Response:** The full response object, same shape as `POST /v1/responses`.

## List Input Items

GET `/v1/responses/{response_id}/input_items` - List the input items of a response ([docs](https://platform.openai.com/docs/api-reference/responses/input-items))

**Query Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `after` | string | ❌ | Pagination cursor (item ID to list items after) |
| `include` | array | ❌ | Additional fields to include (repeat the parameter for multiple values) |
| `limit` | int | ❌ | Results per page |
| `order` | string | ❌ | asc or desc |

**Response:** [`BifrostResponsesInputItemsResponse`](https://github.com/maximhq/bifrost/blob/main/core/schemas/responses.go#L134) with `object: "list"`, `data` (array of input items), `has_more`, `first_id`, `last_id`. Cursor-based pagination with `has_more` flag.

***

## 3. Text Completions (Legacy)

<Warning>
  Text Completions is a legacy API. Use Chat Completions for new implementations.
</Warning>

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier |
| `prompt` | string/array | ✅ | Completion prompt(s) |
| `max_tokens` | int | ❌ | Maximum output tokens |
| `temperature` | float | ❌ | Sampling temperature |
| `top_p` | float | ❌ | Nucleus sampling |
| `stop` | string/array | ❌ | Stop sequences |
| `user` | string | ❌ | **Truncated to 64 chars** |

***

* Array prompts generate multiple completions. Finish reasons: `stop` or `length`. Streaming uses SSE format. `stream_options: { include_usage: true }` is set by default for streaming calls.
* `user` field is truncated to 64 characters or set to nil if it exceeds the limit.

***

## 4. Embeddings

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier |
| `input` | string/[array](https://github.com/maximhq/bifrost/blob/main/core/schemas/embedding.go#L12) | ✅ | Text(s) to embed ([docs](https://platform.openai.com/docs/api-reference/embeddings/create#embeddings-create-input)) |
| `encoding_format` | string | ❌ | `float` or `base64` |
| `dimensions` | int | ❌ | Output embedding dimensions |
| `user` | string | ❌ | **NOT truncated** (unlike chat/text) |

***

* No streaming support. Returns [`embedding`](https://github.com/maximhq/bifrost/blob/main/core/schemas/embedding.go#L30) array with usage counts.

***
