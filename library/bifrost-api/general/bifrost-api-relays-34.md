---
title: "Relays: GET /api/relays/{name}: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relays/{name}: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-33.md
  - by-subject/bifrost-api/general/bifrost-api-relays-35.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relays/{name}: responses (cont. 9).

## GET /api/relays/{name}: responses (cont. 9)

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

## GET /api/relays/{name}: responses (cont. 10)

- body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
- url: string, required. The path callers send requests to, /relay/{name}.
- match_order: array of integer. Indices into routes in the order the gateway tries them, most specific first. Read-only; the stored order only breaks ties.

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## PUT /api/relays/{name}

Update relay

Replaces the relay's configuration. The body is the whole relay, not a patch. name may be omitted or
must equal the path name - a relay cannot be renamed. A secret sent back in its redacted form keeps the
stored value, so a client that only ever sees redacted values can save an edit without holding the
credential; an env. or vault. reference is a real change. The new configuration goes live before it
is stored; if the save fails the previous configuration is restored. Requires the config store; returns
503 when it is disabled.

Operation ID: updateRelay. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/relays/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Relay name |

## PUT /api/relays/{name}: request body

Required: yes.

Content type: application/json. Schema: RelayConfig
A relay as sent on create and update. Secrets may be plain text or env./vault. references.
