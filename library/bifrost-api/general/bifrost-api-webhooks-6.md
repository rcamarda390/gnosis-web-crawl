---
title: "Webhooks: GET /api/webhooks/{id}/deliveries: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Webhooks: GET /api/webhooks/{id}/deliveries: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-webhooks.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-5.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-7.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Webhooks: GET /api/webhooks/{id}/deliveries: parameters.

## GET /api/webhooks/{id}/deliveries: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The webhook endpoint id. |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. A negative value is rejected with a 400. Default: 25 |
| offset | query | no | integer | Number of rows to skip. A negative value is rejected with a 400. Default: 0 |

## GET /api/webhooks/{id}/deliveries: responses

Response 200: A page of delivery history

Content type: application/json. Schema: WebhookDeliveryList

- deliveries: array of WebhookDelivery
  - id: string
  - webhook_id: string. The webhook-id header value; stable across retries of the same event.
  - endpoint_id: string
  - async_job_id: string
  - request_id: string. The async job's inference request id — the same id the LLM logs record. Empty when the job row expired before the attempt.
  - event: WebhookEvent. A terminal async-job event a webhook endpoint can subscribe to: - async_job.completed: an async job finished successfully - async_job.failed: an async job finished with an error. One of: async_job.completed, async_job.failed
  - attempt_no: integer
  - outcome: WebhookDeliveryOutcome. Outcome of a single delivery attempt: - delivered: the receiver returned 2xx - retryable_failure: failed but will be retried - permanent_failure: failed in a way that is not retried - exhausted: retries were used up without success. One of: delivered, retryable_failure, permanent_failure, exhausted
  - status_code: integer. HTTP status the receiver returned, when the attempt reached it.
  - error: string
  - created_at: string (date-time)
  - expires_at: string (date-time)
- pagination: object
  - limit: integer
  - offset: integer
  - total_count: integer

Response 400: Bad request. Schema: BifrostError

Response 503: Logs store is not available.. Schema: BifrostError

## POST /api/webhooks/{id}/rotate-secret

Rotate a webhook signing secret

Generates a new signing secret for the endpoint and returns it once. The
previous secret stops verifying immediately — there is no grace window, so
update your receiver in the same change.

Operation ID: rotateWebhookEndpointSecret. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/webhooks/{id}/rotate-secret: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | The webhook endpoint id. |

## POST /api/webhooks/{id}/rotate-secret: responses

Response 200: Secret rotated; new signing secret returned once.

Content type: application/json. Schema: WebhookEndpointWithSecret
Returned once when an endpoint is created or its secret is rotated. The secret is shown a single time and cannot be retrieved again.

- endpoint: WebhookEndpoint. A registered webhook endpoint. The signing secret is never included in this representation; custom header values are redacted.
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
- secret: string. The signing secret in whsec_ format. Store it now; it is never returned again.

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
