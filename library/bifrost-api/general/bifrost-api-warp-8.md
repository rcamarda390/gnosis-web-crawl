---
title: "Warp: GET /api/warp/conversations/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: GET /api/warp/conversations/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-7.md
  - by-subject/bifrost-api/general/bifrost-api-warp-9.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: GET /api/warp/conversations/{id}.

## GET /api/warp/conversations/{id}

Read one Warp conversation

Returns one of the caller's threads with its transcript, bounded to the
newest messages. Another user's thread returns 404, the same as a
missing one, so the response never confirms that it exists.

Registered only when Warp history storage is available.

Enterprise RBAC: requires WarpSession View.

Operation ID: getWarpConversation. Auth: ManagementBearerAuth.

## GET /api/warp/conversations/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

## GET /api/warp/conversations/{id}: responses

Response 200: The conversation and its transcript

Content type: application/json. Schema: WarpConversationDetail

- id: string, required
- title: string, required. The opening question, trimmed.
- message_count: integer, required
- total_tokens: integer, required. Tokens spent on the thread's answers so far.
- total_cost: number, required. Cost of the thread's answers so far.
- created_at: string (date-time), required
- updated_at: string (date-time), required
- messages: array of WarpStoredMessage, required. The newest messages, oldest first.
  - role: string, required. One of: user, assistant
  - content: string, required
  - tool_calls: array of WarpStoredToolCall
    - name: string, required
    - duration_ms: integer (int64)
    - failed: boolean
    - text_offset: integer. Unicode code points of the answer that preceded this call.
  - error: string
  - error_code: string. The failed turn's error code, as on the chat error frame (budget_exceeded, access_denied, ...). Absent on turns filed before codes were kept.
  - finish_reason: string. partial when the answer was given on the last research step without settling.
  - total_tokens: integer. Tokens spent producing this answer. Absent on user turns.
  - cost: number. Cost of producing this answer. Absent on user turns.
  - created_at: string (date-time), required
  - question: WarpStoredQuestion. The clarifying question a turn ended with, when it ended by asking.
    - question: string, required
    - options: array of object, required
      - label: string, required
      - hint: string. The shorter form sent back to Warp when this option is picked.
    - allow_other: boolean, required
    - kind: string
- truncated: boolean. True when older messages were cut to the transcript bound. message_count still reports the thread's real size.

Response 400: Bad request. Schema: BifrostError

Response 403: Caller lacks WarpSession View (enterprise)

Response 404: Resource not found. Schema: BifrostError

## GET /api/warp/conversations/{id}: responses (cont. 1)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## DELETE /api/warp/conversations/{id}

Delete a Warp conversation

Permanently deletes one of the caller's threads. Another user's thread
returns 404. Threads older than the configured history retention are
also removed automatically.

Registered only when Warp history storage is available.

Enterprise RBAC: requires WarpSession Delete.

Operation ID: deleteWarpConversation. Auth: ManagementBearerAuth.

### DELETE /api/warp/conversations/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### DELETE /api/warp/conversations/{id}: responses

Response 204: Deleted

Response 400: Bad request. Schema: BifrostError

Response 403: Caller lacks WarpSession Delete (enterprise)

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/warp/log-index/backfill

Start a Warp log embedding backfill

Administrators only: the local admin in OSS, Warp Update in enterprise.

Operation ID: startWarpLogEmbeddingBackfill. Auth: ManagementBearerAuth.
