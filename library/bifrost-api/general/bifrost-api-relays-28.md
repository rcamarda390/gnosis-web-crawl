---
title: "Relays: POST /api/relays/usage-preview: request body (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: POST /api/relays/usage-preview: request body (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-27.md
  - by-subject/bifrost-api/general/bifrost-api-relays-29.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: POST /api/relays/usage-preview: request body (cont. 7).

## POST /api/relays/usage-preview: request body (cont. 7)

    - body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
    - inherit_body_overrides: boolean. false stops the relay's body_overrides being applied on this route; only the route's own are sent.. Default: true
    - job: object. The matched call starts an upstream job that is billed once, when it finishes, instead of on every status check. The job id is read from the start reply, Bifrost polls the upstream with the relay's credential until the status is terminal, prices the terminal reply with the job's usage mapping and charges the start call's budgets. The start call is counted as usual and carries the route's fee. A route that starts a job is buffered and billable, and a caller's own status check for a job Bifrost started (a call matching the poll request) is relayed free, with no route of its own.
      - id_path: string, required. Path of the job id in the start reply, for example JobId.
      - poll: object, required. The request Bifrost sends to check a job. {{job.id}} in the path, a header value or the body is replaced with the job id.
      - status_path: string, required. Path of the status in the poll reply, for example JobStatus.
      - succeeded: array of string, required. Statuses that end the job and bill it (case-insensitive).
      - failed: array of string. Statuses that end the job at no charge.
      - interval_seconds: integer. Seconds between polls, default 30.

## POST /api/relays/usage-preview: request body (cont. 8)

      - timeout_seconds: integer. Stop polling after this long, default 3600, at most 7 days. The job is checked once more at the deadline; one still running then is not charged.
      - reused_id_is_new_job: boolean. true when the upstream can return an id it already used for new work (a caller-chosen job id), so a start that returns the id of a job already charged starts a new billable job. By default such a start is a retry of that job and is not charged again.
      - usage: RelayUsageConfig. How a call is measured and priced. The endpoint-level block is inherited by every route; a route's usage overrides it field by field. Paths are gjson paths into a JSON body (usage.pages, DocumentMetadata.Pages). Cost is cost_per_request + extracted cost + billed units * cost_per_unit.
  - skip_route_check: boolean. Relay requests that match no routes[] entry instead of refusing them with 404. Such calls use the method default for billing and the endpoint usage mapping.. Default: false
  - ignore_upstream_cost: boolean. Drop values read at cost_path. The operator's fee and unit pricing still apply.. Default: false
  - body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
- sample: RelayUsagePreviewSample, required. One hypothetical relayed call - what the caller would send and what the upstream would answer. Bodies are the operator's own samples; nothing is fetched from the upstream.
