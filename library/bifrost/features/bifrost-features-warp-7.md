---
title: "Warp: Warp's virtual key"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Warp's virtual key."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-6.md
  - by-subject/bifrost/features/bifrost-features-warp-8.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Warp's virtual key.

## Warp's virtual key

Warp's model calls go out as the person asking. When that person has no user identity of their own, there is nothing to send: the local admin signs in with the admin password, which is not an inference credential, and on a deployment without an identity provider no session names a user. With [inference auth enforced](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md), those calls are refused with virtual key is required.

Set Virtual key in Warp's settings (virtual_key_id) to give Warp a key of its own for that case:

* Who uses it: only a caller with no user identity. A signed-in user is always governed as themselves, by their own access, and never uses Warp's key. A request that already carries a virtual key goes by that key.
* What applies: the key's allowed providers and models, budgets and rate limits. Warp's spend from those calls is attributed to the key on the Logs page, so a budget on the key caps it.
* What does not change: which logs Warp can read. That still follows the person asking (see What data Warp reads).

If the key is deleted later, Warp refuses to start a turn for such a caller until an administrator chooses another. If it is switched off, the model call is refused with virtual key is inactive.

Embedding calls made while indexing skip the plugin pipeline, so they do not appear on the Logs page and are not subject to governance. A backfill reports the embedding tokens and cost it used in its status.

Warp's own requests are never added to its log index, so asking about Warp does not pollute semantic search.

## Chat history

Conversations are saved in the logs store, so history requires a logs store that supports it. Without one, the history routes are not registered and the panel only keeps the current chat.

* Ownership - Each conversation belongs to the user who started it. On a deployment without authentication, all conversations share one owner and everyone sees the same history.
* Retention - An hourly sweep deletes conversations whose last turn is older than Chat history retention (days), 30 by default.
* Cap - Each owner keeps at most 100 conversations. Past that, the oldest are deleted.
* Titles - A conversation is titled with its first question, up to 80 characters.

Through the API, GET /api/warp/conversations lists your conversations, GET /api/warp/conversations/{id} returns one with its messages, and DELETE /api/warp/conversations/{id} deletes one.

## Chat API

The dashboard talks to Warp through POST /api/warp/chat, which you can also call directly:

```bash theme={null}
curl -N -X POST http://localhost:8080/api/warp/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      { "role": "user", "content": "Which provider had the most errors yesterday?" }
    ],
    "stream": true,
    "timezone": "America/New_York"
  }'
```

| Field | Type | Required | Description |
| - | - | - | - |
| messages | array | Yes | The conversation so far. Each entry has role (user or assistant) and content. The last message must be a non-empty user turn. |
| conversation_id | string | No | Continue a saved conversation. Omit it to start a new one. |
| provider, model | string | No | Run this turn on one of the configured models. Omit both for the default model. |
| stream | boolean | No | Stream the answer as server-sent events. |
| timezone | string | No | IANA time zone used to interpret "yesterday" and "this week". |
| utc_offset_minutes | integer | No | UTC offset, used when no time zone is sent. |

A streamed response emits these events: start, delta (answer text), tool_call_start and tool_call_end, question (a clarifying question), error, and done. The done event carries the conversation_id, the finish_reason (partial when Warp ran out of iterations), the iteration count, token usage, and the model and provider used.

See the [Warp API reference](https://docs.getbifrost.ai/api-reference/warp/ask-warp-a-question.md) for full request and response schemas.
