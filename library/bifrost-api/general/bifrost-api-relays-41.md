---
title: "Relays: PUT /api/relays/{name}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-40.md
  - by-subject/bifrost-api/general/bifrost-api-relays-42.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: responses (cont. 3).

## PUT /api/relays/{name}: responses (cont. 3)

  - ca_cert_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- usage: RelayUsageConfig. How a call is measured and priced. The endpoint-level block is inherited by every route; a route's usage overrides it field by field. Paths are gjson paths into a JSON body (usage.pages, DocumentMetadata.Pages). Cost is cost_per_request + extracted cost + billed units * cost_per_unit.
  - (fields of RelayUsageConfig listed above)
- streaming: RelayStreamingConfig. Which requests are relayed as streams rather than buffered.
  - (fields of RelayStreamingConfig listed above)
- routes: array of RelayRouteConfig
  - (fields of RelayRouteConfig listed above)
- skip_route_check: boolean. Relay requests that match no routes[] entry instead of refusing them with 404. Such calls use the method default for billing and the endpoint usage mapping.. Default: false
- ignore_upstream_cost: boolean. Drop values read at cost_path. The operator's fee and unit pricing still apply.. Default: false

## PUT /api/relays/{name}: responses (cont. 4)

- body_overrides: object. Request body fields forced on every call - a dotted path of object keys (include_usage, options.depth) to the JSON value the upstream receives, whatever the caller sent. A missing field is added and a different value replaced; an empty POST, PUT or PATCH body becomes a JSON object, and an empty GET, HEAD or DELETE body stays empty. A body that is not a JSON object, or that names a forced field twice or under different letter case, or has a non-object where a forced path goes deeper (options as a string when options.depth is forced) is refused with 400. A route's fields apply over the relay's for the same path.
- url: string, required. The path callers send requests to, /relay/{name}.
- match_order: array of integer. Indices into routes in the order the gateway tries them, most specific first. Read-only; the stored order only breaks ties.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## DELETE /api/relays/{name}

Delete relay

Removes the relay and stops serving /relay/{name}. Virtual key grants on the relay are deleted with it
and the affected keys are reloaded. Requires the config store; returns 503 when it is disabled.

Operation ID: deleteRelay. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/relays/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Relay name |

### DELETE /api/relays/{name}: responses

Response 204: Relay deleted

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
