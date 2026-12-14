---
title: "Webhooks: Managing Endpoints (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Webhooks: Managing Endpoints (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-webhooks.md
  - by-subject/bifrost/features/bifrost-features-webhooks-3.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Webhooks: Managing Endpoints (cont. 2).

## Managing Endpoints (cont. 2)

> [tab] config.json
>
> Declare endpoints under the top-level webhooks array. They are synced into the database at startup and reconciled by name.
>
> ```json theme={null}
> {
>   "webhooks": [
>     {
>       "name": "order-events",
>       "url": "https://example.com/webhook",
>       "events": ["async_job.completed", "async_job.failed"],
>       "secret": "env.WEBHOOK_SIGNING_SECRET",
>       "include_response": false
>     }
>   ]
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | name | string | Yes | Unique endpoint name; the reconcile key. |
> | url | string | Yes | Delivery URL. HTTPS required unless allow_private_network is set. |
> | events | array | Yes | Subscribed events: async_job.completed, async_job.failed. |
> | secret | string | No | Signing secret in whsec_ format. Best supplied as an env reference (env.MY_VAR); generated when omitted. |
> | headers | object | No | Custom headers sent with every delivery. Values support env.VAR syntax and are encrypted at rest when encryption_key is configured. Reserved delivery headers cannot be overridden. |
> | include_response | boolean | No | Inline the job response into payloads (default false). |
> | allow_private_network | boolean | No | Permit private-network receivers (loopback, RFC 1918, CGNAT) and plain http (default false). Link-local and cloud metadata addresses stay blocked even when this is set. Registering, re-pointing, test-firing, and redelivering to such an endpoint require an authenticated admin: with dashboard auth disabled or unconfigured, POST /api/webhooks, PUT /api/webhooks/{id} (unless the stored private URL is kept), POST /api/webhooks/{id}/test, and redelivery answer 403. Scheduled deliveries are unaffected. |
> | disabled | boolean | No | Register the endpoint without delivering to it (default false). |
>
> > [!NOTE]
> >

## Managing Endpoints (cont. 3)

> > While dashboard auth is disabled or unconfigured, the API refuses to create an endpoint that allows private-network delivery, or to update an endpoint so that it allows it, unless the endpoint already allows it and keeps its stored URL; edits to other fields of such an endpoint are accepted. To register or re-point one, enable dashboard authentication (see [Security best practices](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md)) or define the endpoint in config.json.
>
> > [!NOTE]
> >
> > config.json is the only place you can supply your own signing secret, and an env. reference is the recommended form. Prefer creating endpoints through the UI or API so the secret is generated for you.
>
> The global retention setting lives under client:
>
> ```json theme={null}
> {
>   "client": {
>     "webhook_config": {
>       "delivery_history_retention_days": 30
>     }
>   }
> }
> ```

## Tuning Deliveries

Each endpoint exposes per-endpoint controls. All are optional and fall back to the defaults below.

| Field | Default | Description |
| - | - | - |
| max_retries | 4 | Retries after the first failed attempt. |
| retry_backoff_initial_seconds | 30 | Delay before the first retry; each further retry doubles it. |
| retry_backoff_max_seconds | 1800 | Cap on the per-retry delay. |
| attempt_timeout_seconds | 10 | End-to-end bound for a single delivery attempt. |
| max_response_payload_kbs | 256 | Cap for inlined response/error payloads when include_response is set. Oversized values are omitted and flagged with response_omitted/error_omitted. |
| max_concurrent_deliveries | 10 | Concurrent in-flight deliveries to this endpoint, per node. |

## Next Steps

* [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) — submit jobs and poll for results; webhooks notify you when those jobs finish.
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) — the x-bf-vk keys used to submit async jobs and fetch results.
* [Storage: Logs Store](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) — configure the Logs Store that both Async Inference and Webhooks require.
