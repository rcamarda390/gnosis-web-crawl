---
title: "Relays: POST /api/relays/usage-preview: request body (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: POST /api/relays/usage-preview: request body (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-28.md
  - by-subject/bifrost-api/general/bifrost-api-relays-30.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: POST /api/relays/usage-preview: request body (cont. 9).

## POST /api/relays/usage-preview: request body (cont. 9)

  - method: string. Default: "POST"
  - path: string, required. Request path below the endpoint. A query string may follow, as in /jobs/1?stream=true.
  - headers: object, map of string to string. Request headers, for routes that match on one.
  - accept: string. The Accept header. Read from headers when empty.
  - request_content_type: string
  - request_body: string
  - status_code: integer. Default: 200
  - response_content_type: string
  - response_body: string

Example:

```json
{
  "config": {
    "name": "deepgram",
    "base_url": "https://api.deepgram.com",
    "auth": {
      "type": "header",
      "header_name": "Authorization",
      "value_prefix": "Token "
    },
    "credential": {
      "value": "env.DEEPGRAM_API_KEY"
    },
    "usage": {
      "model_path": "model",
      "model_source": "query",
      "units_path": "metadata.duration",
      "cost_per_unit": 0.0043
    },
    "routes": [
      {
        "method": "POST",
        "path": "/v1/listen"
      }
    ]
  },
  "sample": {
    "method": "POST",
    "path": "/v1/listen?model=nova-3",
    "request_content_type": "audio/wav",
    "response_content_type": "application/json",
    "response_body": "{\"metadata\":{\"duration\":12.5}}"
  }
}
```

## POST /api/relays/usage-preview: responses

Response 200: What the relay would record for the sample

Content type: application/json. Schema: RelayUsagePreview
What the relay would record for the sample call - the route it matched, whether it counts, what it read from each body, and the resulting cost.

- route_index: integer or null. Index into routes[], null when no route matched.
- route_allowed: boolean. False when no route matches and skip_route_check is off - the relay would answer 404.
- billable: boolean
- streams: boolean. Whether the call would be served by the streaming relay.
- counted: boolean. Whether the call reports usage - billable and a 2xx status.
- model_path: string
- model_source: string. One of: , body, query
- model: string
- units_source: string. One of: , response, request
- units_measure: string. One of: , value, chars, body_bytes, body_chars
- units_path: string
- units: number or null. Raw quantity read, null when none.
- units_billed: number or null. Quantity after block rounding and the minimum, null when none.
- units_block_size: number
- units_minimum: number
- cost_per_unit: number
- cost_per_request: number
- extracted_cost: number or null. Value read at cost_path, null when none.
- tokens: one of: RelayPreviewTokens, null
  - variant 1: RelayPreviewTokens
    - input: integer
    - output: integer
    - total: integer
- cost: number. What the log row and budgets would carry.
- notes: array of string. Why a field came out empty, or what the relay would do with this call.

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: No saved relay has the given name. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/relays/{name}

Get relay

Returns one relay with its credentials redacted. Requires the config store; returns 503 when it is disabled.

Operation ID: getRelay. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/relays/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Relay name |

## GET /api/relays/{name}: responses

Response 200: The relay

Content type: application/json. Schema: Relay
A relay as returned by the API - the stored configuration with every secret redacted, plus the path callers use.
