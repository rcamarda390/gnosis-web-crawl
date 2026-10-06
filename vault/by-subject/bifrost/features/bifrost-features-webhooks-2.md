---
title: "Webhooks: The Delivery Payload"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Webhooks: The Delivery Payload."
relates_to: ["bifrost-features-webhooks", "bifrost-features-webhooks-3"]
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: The Delivery Payload.

## The Delivery Payload

Each delivery is a `POST` with a JSON body and three signing headers:

| Header | Meaning |
| - | - |
| `webhook-id` | Unique id for this delivery, and the dedupe key across retries. |
| `webhook-timestamp` | Unix seconds the payload was signed at. |
| `webhook-signature` | Space-separated list of `v1,<base64>` signatures. |

The body:

```json theme={null}
{
  "event": "async_job.completed",
  "created_at": "2026-02-19T08:10:19.412Z",
  "data": {
    "job_id": "1e89b165-d4fe-49e8-beb2-3e157f2df02f",
    "request_type": "chat_completion",
    "status": "completed",
    "status_code": 200,
    "result_url": "/v1/async/chat/completions/1e89b165-d4fe-49e8-beb2-3e157f2df02f",
    "result_expires_at": "2026-02-19T09:10:19.412Z"
  }
}
```

| Field | Meaning |
| - | - |
| `event` | `async_job.completed` or `async_job.failed`. |
| `data.job_id` | The async job id. |
| `data.status` | `completed` or `failed`. |
| `data.result_url` | Relative path to fetch the full result. `GET` it through Bifrost with your usual auth, before `result_expires_at`. |
| `data.response` | The full job response, inlined only when the endpoint sets `include_response` and the response fits `max_response_payload_kbs`. |
| `data.response_omitted` | `true` when a response was too large to inline; fetch it via `result_url` instead. |
| `data.error` | The job's error body, inlined only when the endpoint sets `include_response` and it fits `max_response_payload_kbs`. Present only for `async_job.failed`. |
| `data.error_omitted` | `true` when an error was too large to inline; fetch it via `result_url` instead. |
| `data.result_expired` | `true` when the job's result was already gone at delivery time — the outcome is known, but there is nothing left to fetch. |

***

## Verifying Deliveries

Always verify the signature before trusting a delivery. The signature is `HMAC-SHA256` over the exact bytes `{webhook-id}.{webhook-timestamp}.{body}`, keyed with your endpoint's signing secret, encoded as `v1,<base64>`.

To verify a delivery:

1. **Recompute and compare.** Recompute the HMAC from the secret and the received `webhook-id`, `webhook-timestamp`, and raw body, then compare it (in constant time) against every candidate in the `webhook-signature` header. Accept if **any** matches — the header can carry more than one signature during secret rotation.
2. **Check the timestamp.** Reject deliveries whose `webhook-timestamp` is outside a tolerance window (5 minutes is a good default) to blunt replay attacks.
3. **Dedupe on `webhook-id`.** Retries reuse the id, so process each id at most once.

The signing secret (`whsec_...`) is shown **once** when you create the endpoint. Store it where your receiver can read it, and never hard-code it.

<Tip>
  The [`examples/webhooks`](https://github.com/maximhq/bifrost/tree/main/examples/webhooks) receiver is a complete, dependency-free Go implementation of this verification you can copy from — its tests pin the same reference vector Bifrost signs with.
</Tip>

***
