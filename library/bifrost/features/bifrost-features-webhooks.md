---
title: "Webhooks"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Webhooks."
relates_to:
  - by-subject/bifrost/features/bifrost-features-webhooks-2.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Webhooks.

> Get a signed callback when an async inference job finishes, instead of polling for it.

## Overview

Webhooks are the push half of [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md). Instead of polling GET /v1/async/.../{job_id} until a job reaches a terminal state, register an endpoint and name it on submit, and Bifrost delivers a signed HTTP POST the moment that job completes or fails.

Every delivery is signed in the [Standard Webhooks](https://www.standardwebhooks.com/) format so your receiver can verify it came from your Bifrost instance and was not altered in transit.

> [!NOTE]
>
> Webhooks fire only for async inference jobs. Like Async Inference, this is a gateway-only feature and requires a Logs Store to be configured.

Events:

| Event | Fires when |
| - | - |
| async_job.completed | An async job finishes successfully. |
| async_job.failed | An async job finishes with an error. |

## How It Works

```mermaid theme={null}
sequenceDiagram
    participant Worker as Async Worker
    participant Dispatcher as Webhook Dispatcher
    participant Endpoint as Your Endpoint

    Worker->>Dispatcher: Job reached completed / failed
    Dispatcher->>Dispatcher: Render payload + sign (HMAC-SHA256)
    Dispatcher->>Endpoint: POST signed delivery
    alt 2xx response
        Endpoint-->>Dispatcher: Delivered
    else non-2xx / timeout
        Endpoint-->>Dispatcher: Failed
        Dispatcher->>Endpoint: Retry with exponential backoff
    end
```

Delivery is at-least-once: a failed attempt is retried with exponential backoff, and every attempt for the same event reuses the same webhook-id. Your receiver must be idempotent — dedupe on webhook-id.

## Triggering a Delivery

Registering an endpoint does not, by itself, cause any deliveries. Delivery is opt-in per async job: the submit request must carry an x-bf-async-webhook header naming the endpoint to notify.

```bash theme={null}
curl -X POST http://localhost:8080/v1/async/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: sk-bf-your-virtual-key" \
  -H "x-bf-async-webhook: order-events" \
  -d '{ "model": "openai/gpt-4o-mini", "messages": [...] }'
```

* The name must resolve to an existing, enabled endpoint. If it doesn't, the submit request itself fails, rather than accepting the job and silently dropping the notification.
* The endpoint must still be enabled and subscribed to the resulting event (async_job.completed or async_job.failed) when the job finishes. If it isn't, the job completes normally but no delivery is enqueued.
* Jobs submitted without the header never trigger a webhook, regardless of how many endpoints are registered.

See [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) for the full submit flow.
