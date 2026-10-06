---
title: "Async Inference: Polling for Results"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/async-inference.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Async Inference: Polling for Results."
relates_to: ["bifrost-features-async-inference"]
---

# Async Inference

> Source: https://docs.getbifrost.ai/features/async-inference.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Async Inference: Polling for Results.

## Polling for Results

Use `GET` on the matching endpoint with the returned `job_id`.

```bash theme={null}
curl -X GET http://localhost:8080/v1/async/chat/completions/1e89b165-d4fe-49e8-beb2-3e157f2df02f \
  -H "x-bf-vk: sk-bf-your-virtual-key"
```

**Response codes:**

* `202 Accepted`: job is still `pending` or `processing`
* `200 OK`: job is `completed` or `failed`

**Pending example (`202`)**

```json theme={null}
{
  "id": "1e89b165-d4fe-49e8-beb2-3e157f2df02f",
  "status": "pending",
  "created_at": "2026-02-19T08:10:17.831Z"
}
```

**Completed example (`200`)**

```json theme={null}
{
  "id": "1e89b165-d4fe-49e8-beb2-3e157f2df02f",
  "status": "completed",
  "created_at": "2026-02-19T08:10:17.831Z",
  "completed_at": "2026-02-19T08:10:19.412Z",
  "expires_at": "2026-02-19T09:10:19.412Z",
  "status_code": 200,
  "result": {
    "id": "chatcmpl-123",
    "object": "chat.completion"
  }
}
```

**Failed example (`200`)**

```json theme={null}
{
  "id": "1e89b165-d4fe-49e8-beb2-3e157f2df02f",
  "status": "failed",
  "created_at": "2026-02-19T08:10:17.831Z",
  "completed_at": "2026-02-19T08:10:19.412Z",
  "expires_at": "2026-02-19T09:10:19.412Z",
  "status_code": 429,
  "error": {
    "error": {
      "message": "rate limit exceeded",
      "type": "rate_limit_error"
    }
  }
}
```

## Job Lifecycle

| Status | Meaning | Transition Trigger |
| - | - | - |
| `pending` | Job record is created and queued | Immediate status on submit |
| `processing` | Background worker has picked up the job | Worker starts execution |
| `completed` | Operation succeeded and result is stored | Provider call completes successfully |
| `failed` | Operation failed and error is stored | Provider call returns a Bifrost error |

## Result TTL and Expiration

* Default TTL is **3600 seconds (1 hour)**.
* TTL starts from **completion time**, not submission time.
* Server default is configured in `client.async_job_result_ttl`.
* Per-request override uses `x-bf-async-job-result-ttl`.
* If the header is invalid or `<= 0`, Bifrost falls back to the default TTL.
* Expired jobs return `404 Job not found or expired`.
* Expired async jobs are cleaned up every minute.

## Webhook Notifications

No webhook fires by default, even if you have endpoints registered. Delivery is opt-in per request:

* Pass `x-bf-async-webhook: <endpoint-name>` on the submit request, naming a [Webhook](/features/webhooks) endpoint you already created.
* The name must resolve to an existing, enabled endpoint, otherwise the submit request itself fails.
* The endpoint must also be subscribed to `async_job.completed`/`async_job.failed` at the time the job finishes. If it isn't, the submit request still succeeds, but no delivery happens.
* The header only affects submission; it has no effect on the poll (`GET`) request.

## Virtual Key Authorization

* If a job is created with a virtual key, the job stores that virtual key identity.
* Polling must use the same virtual key value.
* Missing or mismatched virtual keys fail lookup and return `404 Job not found or expired`.
* Jobs created without a virtual key are not virtual-key scoped, so they can be polled by any caller that passes your gateway auth/middleware checks.

## Observability

* Async executions are logged like synchronous requests.
* The logging metadata includes `isAsyncRequest: true`, which appears as an **Async** badge in the Logs UI.
* Background execution still uses Bifrost request APIs, so LLM plugin hooks (governance, logging, cost tracking, etc.) are executed for the actual inference run.

## Limitations

* Gateway-only feature (not available in Go SDK).
* Streaming is not supported on async endpoints.
* Requires Logs Store to register async routes.
* Jobs stuck in `processing` are not auto-expired by TTL cleanup. Cleanup only deletes jobs with `expires_at` set (completed/failed).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
