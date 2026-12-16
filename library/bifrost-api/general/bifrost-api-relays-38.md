---
title: "Relays: PUT /api/relays/{name}: request body (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: request body (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-37.md
  - by-subject/bifrost-api/general/bifrost-api-relays-39.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: request body (cont. 7).

## PUT /api/relays/{name}: request body (cont. 7)

- routes: array of RelayRouteConfig
  - id: string. Stable route ID (a lowercase UUID) that relay_configs name. On update, send a route's ID back to keep it; a route sent without one keeps the ID of the stored route with the same method, path and headers, or gets a new ID when none matches. An ID that is not one of the relay's routes is rejected with 400.
  - method: string, required. One of: GET, POST, PUT, PATCH, DELETE, HEAD
  - path: string, required. Segment glob below the endpoint, for example /v1/search or /jobs/*. A trailing `/**` matches the prefix and everything below it, and one middle `/**/` matches 1 to 80 segments. Neither takes a . or .. segment, with or without ;params, and a middle `/**/` never takes an empty one.
  - headers: object, map of string to string. Request headers that must also match - header name (case-insensitive) to a value glob, for example X-Amz-Target: Textract.Get*.
  - enabled: boolean. When false, requests matching the route are refused with 404.. Default: true
  - billable: boolean. When false the call is relayed but neither counted nor charged. Defaults to true for POST and false for every other method.
  - stream: boolean. Forces the streaming (true) or buffered (false) relay for this route.
  - usage: RelayUsageConfig. How a call is measured and priced. The endpoint-level block is inherited by every route; a route's usage overrides it field by field. Paths are gjson paths into a JSON body (usage.pages, DocumentMetadata.Pages). Cost is cost_per_request + extracted cost + billed units * cost_per_unit.
    - (fields of RelayUsageConfig listed above)

## PUT /api/relays/{name}: request body (cont. 8)

  - body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
  - inherit_body_overrides: boolean. false stops the relay's body_overrides being applied on this route; only the route's own are sent.. Default: true
  - job: object. The matched call starts an upstream job that is billed once, when it finishes, instead of on every status check. The job id is read from the start reply, Bifrost polls the upstream with the relay's credential until the status is terminal, prices the terminal reply with the job's usage mapping and charges the start call's budgets. The start call is counted as usual and carries the route's fee. A route that starts a job is buffered and billable, and a caller's own status check for a job Bifrost started (a call matching the poll request) is relayed free, with no route of its own.
    - id_path: string, required. Path of the job id in the start reply, for example JobId.
    - poll: object, required. The request Bifrost sends to check a job. {{job.id}} in the path, a header value or the body is replaced with the job id.
      - method: string. One of: GET, POST, PUT, PATCH, DELETE, HEAD. Default: "POST"
      - path: string, required. Rooted path below the base URL, may contain {{job.id}} and a query.
      - headers: object, map of string to string. Literal headers, values may contain {{job.id}}. Credential headers are refused; the relay adds its own.
