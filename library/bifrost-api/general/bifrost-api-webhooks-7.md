---
title: "Webhooks: POST /api/webhooks/{id}/test"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Webhooks: POST /api/webhooks/{id}/test."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-webhooks.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-6.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Webhooks: POST /api/webhooks/{id}/test.

## POST /api/webhooks/{id}/test

Send a test delivery

Sends a sample signed delivery for the chosen event through the production
signing path.

Operation ID: testWebhookEndpoint. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/webhooks/{id}/test: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The webhook endpoint id. |

### POST /api/webhooks/{id}/test: request body

Required: no.

Content type: application/json. Schema: TestWebhookRequest

- event: WebhookEvent. A terminal async-job event a webhook endpoint can subscribe to: - async_job.completed: an async job finished successfully - async_job.failed: an async job finished with an error. One of: async_job.completed, async_job.failed

### POST /api/webhooks/{id}/test: responses

Response 200: Test delivery attempted

Content type: application/json. Schema: TestWebhookResponse

- delivered: boolean. True when the receiver answered with a 2xx status.
- receiver_status_code: integer. The HTTP status the receiver returned. Present when the request reached the receiver.
- error: string. Failure reason when the delivery could not be completed.

Response 400: Bad request. Schema: BifrostError

Response 403: The endpoint allows private-network delivery and the caller is not authenticated (dashboard auth unconfigured). Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError
