---
title: "Webhooks: Managing Endpoints"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Webhooks: Managing Endpoints."
relates_to:
  - by-subject/bifrost/features/bifrost-features-webhooks.md
  - by-subject/bifrost/features/bifrost-features-webhooks-2.md
  - by-subject/bifrost/features/bifrost-features-webhooks-4.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Webhooks: Managing Endpoints.

## Managing Endpoints

> [tab] Web UI
>
> Open Webhooks in the sidebar to see your endpoints and their status.
>
> Webhooks page in the Bifrost Web UI showing a table of endpoints with their name, URL, subscribed events, and enabled status
>
> 1. Select Add Endpoint.
> 2. Enter a unique Name and the delivery URL (HTTPS unless the endpoint allows private networks).
> 3. Choose the events to subscribe to (async_job.completed, async_job.failed).
> 4. Optionally add custom headers (for example an Authorization value your receiver requires) and toggle Include response to inline job responses.
>
> Add Endpoint form in the Bifrost Web UI showing the Name, URL, events selector, custom headers, and Include response fields
>
> 5. Save. The signing secret is shown once in a dialog — copy it now; you cannot retrieve it again.
>
> Signing secret dialog in the Bifrost Web UI showing the one-time whsec\_ secret with a copy button and a link to the verification docs
>
> 6. Open an endpoint to see its recent deliveries, send a Test delivery, or Rotate secret if a secret is ever exposed. Rotation takes effect immediately with no grace window, so update your receiver in the same change.
>
> Endpoint deliveries panel in the Bifrost Web UI showing recent delivery attempts with their status codes alongside the Test and Rotate secret actions
>
> 7. For anything beyond the last few deliveries, use View delivery history to open the dedicated deliveries page at /workspace/webhooks/deliveries. It lists deliveries across every endpoint and filters by outcome, event, response status class (2xx/4xx/5xx/no response), webhook, and time range, with lookup by request ID or delivery ID. Arriving from an endpoint pre-selects that webhook; clear the filter to see deliveries fleet-wide.
>
> > [!NOTE]
> >

## Managing Endpoints (cont. 1)

> > Rows are grouped by delivery, not by attempt: one row is one notification owed to the endpoint, and its 503 → 503 → 200 chips are that delivery's attempts. A delivery that was manually redelivered expands to show each send separately.

> [tab] API
>
> Create an endpoint. The signing secret is server-generated and returned once in the create response — it is never accepted as input.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/webhooks \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "order-events",
>     "url": "https://example.com/webhook",
>     "events": ["async_job.completed", "async_job.failed"],
>     "include_response": false
>   }'
> ```
>
> Other operations:
>
> | Method | Path | Purpose |
> | - | - | - |
> | GET | /api/webhooks | List endpoints (supports search, event, and status filters). |
> | POST | /api/webhooks | Create an endpoint; returns the signing secret once. |
> | GET | /api/webhooks/{id} | Get one endpoint. |
> | PUT | /api/webhooks/{id} | Update an endpoint. The secret is immutable here. |
> | DELETE | /api/webhooks/{id} | Delete an endpoint. |
> | POST | /api/webhooks/{id}/rotate-secret | Rotate the signing secret; returns the new secret once. |
> | POST | /api/webhooks/{id}/test | Send a test delivery for a chosen event. |
> | GET | /api/webhooks/{id}/deliveries | List delivery history for the endpoint. |
> | GET | /api/webhooks/deliveries | Search delivery history across endpoints, with filters. |
> | POST | /api/webhooks/deliveries/{id}/redeliver | Re-queue a past delivery. |
>
> > [!NOTE]
> >
> > The secret is never returned again after creation or rotation, and cannot be set or changed through the create/update body. Rotating is the only way to change it.
