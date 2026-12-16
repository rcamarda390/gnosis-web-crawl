---
title: "Relays: PUT /api/relays/{name}: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-36.md
  - by-subject/bifrost-api/general/bifrost-api-relays-38.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: request body (cont. 5).

## PUT /api/relays/{name}: request body (cont. 5)

      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - password: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - ca_cert_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
- usage: RelayUsageConfig. How a call is measured and priced. The endpoint-level block is inherited by every route; a route's usage overrides it field by field. Paths are gjson paths into a JSON body (usage.pages, DocumentMetadata.Pages). Cost is cost_per_request + extracted cost + billed units * cost_per_unit.

## PUT /api/relays/{name}: request body (cont. 6)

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
