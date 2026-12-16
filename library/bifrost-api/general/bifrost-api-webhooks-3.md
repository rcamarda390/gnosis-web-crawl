---
title: "Webhooks: GET /api/webhooks/deliveries"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Webhooks: GET /api/webhooks/deliveries."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-webhooks.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-2.md
  - by-subject/bifrost-api/general/bifrost-api-webhooks-4.md
---

# Webhooks

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#webhooks · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Webhooks: GET /api/webhooks/deliveries.

## GET /api/webhooks/deliveries

Search delivery history

Returns one page of delivery-attempt history across every endpoint the
filters select, newest first. Unlike the per-endpoint
/api/webhooks/{id}/deliveries route, every filter is optional, so an
unfiltered call returns history for all endpoints.

Pagination is by delivery group (webhook_id), not by individual attempt:
a page holds every attempt of the deliveries it covers, so deliveries
can hold more entries than limit, and total_count counts deliveries
rather than attempts.

Filters select delivery groups, not attempts — a delivery is on the page
if any of its attempts matches — and the matched delivery is then returned
with its full attempt sequence intact.

Operation ID: searchWebhookDeliveries. Auth: ManagementBearerAuth.

## GET /api/webhooks/deliveries: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| endpoint_ids | query | no | string | Comma-separated webhook endpoint ids. Omit for all endpoints. |
| events | query | no | string | Comma-separated event names, e.g. async_job.completed. |
| outcomes | query | no | string | Comma-separated delivery outcomes: delivered, retryable_failure, permanent_failure, exhausted. |
| status_class | query | no | string | Comma-separated response status bands: 2xx, 4xx, 5xx, or none for attempts where no response arrived. Bands are alternatives (OR). |
| request_id | query | no | string | Exact inference request id the delivery was raised for. |
| delivery_id | query | no | string | Exact delivery-run id (the webhook-id wire header). |
| start_time | query | no | string (date-time) | RFC3339 lower bound on attempt time. Ignored when period is set. |
| end_time | query | no | string (date-time) | RFC3339 upper bound on attempt time. Ignored when period is set. |
| period | query | no | string | Window resolved server-side. Takes precedence over start_time / end_time. Sliding periods (1h to 30d) end now; calendar periods (today, this_week, this_month) start at midnight in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in. Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. A negative value is rejected with a 400. Default: 25 |
| offset | query | no | integer | Number of rows to skip. A negative value is rejected with a 400. Default: 0 |

## GET /api/webhooks/deliveries: responses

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
