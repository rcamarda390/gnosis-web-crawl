---
title: "Webhooks: POST /api/webhooks/deliveries/{id}/redeliver"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Webhooks: POST /api/webhooks/deliveries/{id}/redeliver."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-webhooks.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-3.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-5.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Webhooks: POST /api/webhooks/deliveries/{id}/redeliver.

## POST /api/webhooks/deliveries/{id}/redeliver

Re-queue a delivery

Re-queues the delivery a history record belongs to, under its original
webhook-id so receivers can deduplicate the replay.

Operation ID: redeliverWebhook. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/webhooks/deliveries/{id}/redeliver: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The delivery history record id to re-queue. |

### POST /api/webhooks/deliveries/{id}/redeliver: responses

Response 202: Redelivery queued

Content type: application/json. Schema: RedeliverWebhookResponse

- status: string
- webhook_id: string. The original delivery's webhook-id, reused so receivers can deduplicate the replay.

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 409: This delivery is already in flight.. Schema: BifrostError

## GET /api/webhooks/{id}

Get a webhook endpoint

Operation ID: getWebhookEndpoint. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/webhooks/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The webhook endpoint id. |

### GET /api/webhooks/{id}: responses

Response 200: The webhook endpoint

Content type: application/json. Schema: WebhookEndpoint
A registered webhook endpoint. The signing secret is never included in this representation; custom header values are redacted.

- id: string
- name: string
- url: string
- events: array of WebhookEvent
- headers: object, map of string to object. Custom delivery header values, redacted.
  - value: string
  - ref: string
  - type: string
- include_response: boolean
- allow_private_network: boolean
- disabled: boolean
- max_retries: integer
- retry_backoff_initial_seconds: integer
- retry_backoff_max_seconds: integer
- attempt_timeout_seconds: integer
- max_response_payload_kbs: integer
- max_concurrent_deliveries: integer
- consecutive_failures: integer. Number of consecutive failed deliveries; reset on the next success.
- last_success_at: string (date-time)
- last_failure_at: string (date-time)
- config_hash: string
- created_at: string (date-time)
- updated_at: string (date-time)

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/webhooks/{id}

Update a webhook endpoint

Updates a webhook endpoint. The signing secret is immutable here — use the
rotate-secret endpoint to change it.

Operation ID: updateWebhookEndpoint. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/webhooks/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The webhook endpoint id. |
