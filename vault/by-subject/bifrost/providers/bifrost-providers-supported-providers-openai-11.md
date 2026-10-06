---
title: "OpenAI: 14. Context Compaction"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenAI: 14. Context Compaction."
relates_to: ["bifrost-providers-supported-providers-openai", "bifrost-providers-supported-providers-openai-10"]
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenAI: 14. Context Compaction.

## 14. Context Compaction

Compresses a conversation into an opaque encrypted item that can be reused in future Responses API calls, reducing token costs for long-running conversations.

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier |
| `input` | string/array | ✅\* | Conversation to compact. Required unless `previous_response_id` is set. Accepts the same format as the Responses API `input` field, including prior compaction items (`type: "response.compaction"`). |
| `previous_response_id` | string | ✅\* | ID of a previously stored response to compact instead of sending full input. |
| `instructions` | string | ❌ | System instructions preserved across the compacted context. |
| `prompt_cache_key` | string | ❌ | Prompt caching key. |
| `prompt_cache_retention` | string | ❌ | Cache retention duration. |
| `service_tier` | string | ❌ | Service tier preference. |
| `fallbacks` | array | ❌ | Bifrost fallback model list. |

**Endpoint**: `POST /v1/responses/compact`

***

## Common Error Codes

HTTP Status → Error Type mapping:

* `400` - `invalid_request_error`
* `401` - `authentication_error`
* `403` - `permission_error`
* `404` - `not_found_error`
* `429` - `rate_limit_error`
* `500` - `api_error`

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
