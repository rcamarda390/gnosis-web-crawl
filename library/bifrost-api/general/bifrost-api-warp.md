---
title: "Warp"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp-2.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp.

Configuration for Warp, the dashboard agent that answers questions about the deployment's own telemetry

Operations: 13.

## POST /api/warp/chat

Ask Warp a question

Runs Warp's agent loop over the deployment's telemetry and returns an
answer.

The route is always registered, and answers 503 while Warp cannot
work. The body carries a machine-readable reason, so "present but
unusable" stays distinguishable from "absent" without the state being
permanent: a deployment that enables logging after startup begins serving
this route without a restart.

The model's context is client-sent: messages carries the thread so far.
Where Warp history is available the server also files each turn under
conversation_id so the thread can be listed and reopened through
/api/warp/conversations. Omit conversation_id to start a new thread;
its id comes back on the done event or in the JSON body.

Data visibility equals the caller's own. Every tool query runs against
the caller's row-level scope, so Warp can never surface data the caller
could not already retrieve from the logs API directly.

The turn runs on Warp's default model unless the body names another with
provider and model. Only a model the configuration exposes is
accepted; anything else is a 400 and no model is called.

With stream: true (the default) the response is text/event-stream. Both
modes run the identical loop; only the sink differs.

Enterprise RBAC: requires WarpSession View.

Operation ID: warpSession. Auth: ManagementBearerAuth.

## POST /api/warp/chat: request body

Required: yes.

Content type: application/json. Schema: WarpSessionRequest

- messages: array of object, required. The full conversation so far, oldest first. Roles must be user or assistant; a client-supplied system turn is rejected, since it would let a caller displace the instructions that keep Warp from inventing numbers. Long threads are trimmed server-side, always keeping the opening turn - it usually carries the framing everything after it depends on.
  - role: string, required. One of: user, assistant
  - content: string, required
  - question: boolean. Marks an assistant turn that was a clarifying question rather than an answer.
- conversation_id: string. Continues an existing thread in the caller's history. Omit it to start a new one; the new thread's id comes back on the done event or in the JSON body.
- provider: string. With model, names which of Warp's configured models answers this turn: the default, or one of additional_models. Omit both to use the default. A pair the operator has not exposed is rejected with 400, so a request can only ever choose among the configured models, and the provider key is always the configured entry's own.
- model: string. See provider. The two are given together or not at all.
- stream: boolean. Selects the transport, not the behaviour. true streams SSE frames; false returns one JSON body. Both run the same loop.. Default: true
- timezone: string. The asker's IANA zone identifier (e.g. "Asia/Kolkata"), used to resolve calendar days. An empty or unrecognized value falls back to utc_offset_minutes.
- utc_offset_minutes: integer. The asker's current UTC offset in minutes east of UTC (e.g. 330 for IST). Used only when no usable timezone is sent. Omitted or out-of-range means UTC.

## POST /api/warp/chat: responses

Response 200: The answer. text/event-stream when streaming, otherwise a single JSON body. SSE frames are event: <type> with a JSON payload. Types are start, delta (an answer fragment), tool_call_start, tool_call_end, error and done. error is terminal and is never followed by done. A client that treats done as the only completion signal will read a failed request as a successful one, so both must end the stream.

Content type: text/event-stream. Schema: string
Content type: application/json. Schema: WarpSessionResponse
The non-streaming body - the same events, assembled.
