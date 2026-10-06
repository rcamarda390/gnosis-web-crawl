---
title: "Webhooks: Managing Endpoints"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Webhooks: Managing Endpoints."
relates_to: ["bifrost-features-webhooks", "bifrost-features-webhooks-2", "bifrost-features-webhooks-4"]
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: Managing Endpoints.

## Managing Endpoints

<Tabs group="config-method">
  <Tab title="Web UI">
    Open **Webhooks** in the sidebar to see your endpoints and their status.

    <Frame>
      <img src="https://mintcdn.com/bifrost/WiR95_2o0a8gAv7y/media/ui-webhooks-list.png?fit=max&auto=format&n=WiR95_2o0a8gAv7y&q=85&s=875c875e2119f82425bc3bdddd4c8086" alt="Webhooks page in the Bifrost Web UI showing a table of endpoints with their name, URL, subscribed events, and enabled status" width="3492" height="2366" data-path="media/ui-webhooks-list.png" />
    </Frame>

    1. Select **Add Endpoint**.
    2. Enter a unique **Name** and the delivery **URL** (HTTPS unless the endpoint allows private networks).
    3. Choose the **events** to subscribe to (`async_job.completed`, `async_job.failed`).
    4. Optionally add custom **headers** (for example an `Authorization` value your receiver requires) and toggle **Include response** to inline job responses.

    <Frame>
      <img src="https://mintcdn.com/bifrost/WiR95_2o0a8gAv7y/media/ui-webhooks-create.png?fit=max&auto=format&n=WiR95_2o0a8gAv7y&q=85&s=1fb1a1f3efbc9f69213e73175e463fcd" alt="Add Endpoint form in the Bifrost Web UI showing the Name, URL, events selector, custom headers, and Include response fields" width="3492" height="2366" data-path="media/ui-webhooks-create.png" />
    </Frame>

    5. Save. The **signing secret is shown once** in a dialog — copy it now; you cannot retrieve it again.

    <Frame>
      <img src="https://mintcdn.com/bifrost/WiR95_2o0a8gAv7y/media/ui-webhooks-secret.png?fit=max&auto=format&n=WiR95_2o0a8gAv7y&q=85&s=2d6f8ce04cab20176f3a96ffb177dca9" alt="Signing secret dialog in the Bifrost Web UI showing the one-time whsec_ secret with a copy button and a link to the verification docs" width="3492" height="2366" data-path="media/ui-webhooks-secret.png" />
    </Frame>

## Managing Endpoints (cont. 1)

    6. Open an endpoint to see its **recent deliveries**, send a **Test** delivery, or **Rotate secret** if a secret is ever exposed. Rotation takes effect immediately with no grace window, so update your receiver in the same change.

    <Frame>
      <img src="https://mintcdn.com/bifrost/WiR95_2o0a8gAv7y/media/ui-webhooks-deliveries.png?fit=max&auto=format&n=WiR95_2o0a8gAv7y&q=85&s=4a794d2644d6ce023d60fbaf9f1b4e76" alt="Endpoint deliveries panel in the Bifrost Web UI showing recent delivery attempts with their status codes alongside the Test and Rotate secret actions" width="3492" height="2366" data-path="media/ui-webhooks-deliveries.png" />
    </Frame>

    7. For anything beyond the last few deliveries, use **View delivery history** to open the dedicated deliveries page at `/workspace/webhooks/deliveries`. It lists deliveries across every endpoint and filters by outcome, event, response status class (`2xx`/`4xx`/`5xx`/no response), webhook, and time range, with lookup by request ID or delivery ID. Arriving from an endpoint pre-selects that webhook; clear the filter to see deliveries fleet-wide.

    <Note>
      Rows are grouped by delivery, not by attempt: one row is one notification owed to the endpoint, and its `503 → 503 → 200` chips are that delivery's attempts. A delivery that was manually redelivered expands to show each send separately.
    </Note>
  </Tab>

  <Tab title="API">
    Create an endpoint. The signing secret is **server-generated** and returned once in the create response — it is never accepted as input.

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/webhooks \
      -H "Content-Type: application/json" \
      -d '{
        "name": "order-events",
        "url": "https://example.com/webhook",
        "events": ["async_job.completed", "async_job.failed"],
        "include_response": false
      }'
    ```

    Other operations:
