---
title: "Relays: PUT /api/relays/{name}: request body (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: request body (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-38.md
  - by-subject/bifrost-api/general/bifrost-api-relays-40.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: request body (cont. 9).

## PUT /api/relays/{name}: request body (cont. 9)

      - body: string. Literal body, may contain {{job.id}} (JSON-escaped in a JSON body).
      - content_type: string. Content type of the body, default application/json.
    - status_path: string, required. Path of the status in the poll reply, for example JobStatus.
    - succeeded: array of string, required. Statuses that end the job and bill it (case-insensitive).
    - failed: array of string. Statuses that end the job at no charge.
    - interval_seconds: integer. Seconds between polls, default 30.
    - timeout_seconds: integer. Stop polling after this long, default 3600, at most 7 days. The job is checked once more at the deadline; one still running then is not charged.
    - reused_id_is_new_job: boolean. true when the upstream can return an id it already used for new work (a caller-chosen job id), so a start that returns the id of a job already charged starts a new billable job. By default such a start is a retry of that job and is not charged again.
    - usage: RelayUsageConfig. How a call is measured and priced. The endpoint-level block is inherited by every route; a route's usage overrides it field by field. Paths are gjson paths into a JSON body (usage.pages, DocumentMetadata.Pages). Cost is cost_per_request + extracted cost + billed units * cost_per_unit.
      - (fields of RelayUsageConfig listed above)
- skip_route_check: boolean. Relay requests that match no routes[] entry instead of refusing them with 404. Such calls use the method default for billing and the endpoint usage mapping.. Default: false
- ignore_upstream_cost: boolean. Drop values read at cost_path. The operator's fee and unit pricing still apply.. Default: false

## PUT /api/relays/{name}: request body (cont. 10)

- body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.

## PUT /api/relays/{name}: responses

Response 200: Relay updated

Content type: application/json. Schema: Relay
A relay as returned by the API - the stored configuration with every secret redacted, plus the path callers use.
