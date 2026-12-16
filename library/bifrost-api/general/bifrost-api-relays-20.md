---
title: "Relays: POST /api/relays: request body (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: POST /api/relays: request body (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-19.md
  - by-subject/bifrost-api/general/bifrost-api-relays-21.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: POST /api/relays: request body (cont. 6).

## POST /api/relays: request body (cont. 6)

  - model_path: string. Where the model is read - a request body path, or a query parameter when model_source is query.
  - model_source: string. One of: body, query. Default: "body"
  - input_tokens_path: string. Response body path of the input token count. Token counts are logged, never priced.
  - output_tokens_path: string. Response body path of the output token count.
  - total_tokens_path: string. Response body path of the total token count.
  - cost_path: string. Response body path of a provider-reported cost in USD. Arrays are summed.
  - cost_per_request: number. Flat USD fee added to every billable call. A route may set 0 to waive the endpoint fee.
  - units_path: string. Path of the billable quantity (pages, credits, text). Ignored for body_bytes and body_chars.
  - units_source: string. Which body the quantity is read from - what the upstream reports, or what the caller sent.. One of: response, request. Default: "response"
  - units_measure: string. value is the number at units_path; chars the character count of the string there; body_bytes the byte length of the whole body; body_chars the character count of the whole body, any content type.. One of: value, chars, body_bytes, body_chars. Default: "value"
  - cost_per_unit: number. USD per billed unit.
  - units_block_size: number. Bill per started block of this many raw units (for example 100 characters). Unset bills the raw quantity exactly; an explicit 1 rounds fractional quantities up.
  - units_minimum: number. Least number of billed units once a quantity was read.. Default: 0
- streaming: RelayStreamingConfig. Which requests are relayed as streams rather than buffered.
  - paths: array of string. Path globs whose replies are always relayed as streams. Elsewhere a route's stream flag decides, and without one the upstream reply does - a text/event-stream response streams, anything else is buffered and priced. Nothing the caller sends (Accept, a stream flag) selects streaming.

## POST /api/relays: request body (cont. 7)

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
