---
title: "Configuration: PUT /api/config: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-9.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-11.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 2).

## PUT /api/config: request body (cont. 2)

      - value: one of: one of: any, any, object, object. Static tag value: a literal, or "env.MY_VAR" to read it from the environment of each node. Vault references are not supported. A literal uses the same characters as a key and is at most 256 characters, counting a character outside the Basic Multilingual Plane twice as S3 does; an env reference has no length limit of its own. The object forms are how a saved value reads back: {"value", "type": "plain_text"} for a literal, {"value", "ref", "type": "env"} for a reference, whose value is empty or redacted.
    - agent_logs: array of one of: any, any
      - key: string, required. Tag key: letters, digits, spaces and + - = . _ : / @. Must not start with aws:, in any letter case, after leading spaces.
      - field: string. Log field the tag value is read from, such as provider, model or virtual_key_name. See object_storage_tag_catalog for each table's fields.
      - value: one of: one of: any, any, object, object. Static tag value: a literal, or "env.MY_VAR" to read it from the environment of each node. Vault references are not supported. A literal uses the same characters as a key and is at most 256 characters, counting a character outside the Basic Multilingual Plane twice as S3 does; an env reference has no length limit of its own. The object forms are how a saved value reads back: {"value", "type": "plain_text"} for a literal, {"value", "ref", "type": "env"} for a reference, whose value is empty or redacted.
    - relay_logs: array of one of: any, any
      - key: string, required. Tag key: letters, digits, spaces and + - = . _ : / @. Must not start with aws:, in any letter case, after leading spaces.
      - field: string. Log field the tag value is read from, such as provider, model or virtual_key_name. See object_storage_tag_catalog for each table's fields.

## PUT /api/config: request body (cont. 3)

      - value: one of: one of: any, any, object, object. Static tag value: a literal, or "env.MY_VAR" to read it from the environment of each node. Vault references are not supported. A literal uses the same characters as a key and is at most 256 characters, counting a character outside the Basic Multilingual Plane twice as S3 does; an env reference has no length limit of its own. The object forms are how a saved value reads back: {"value", "type": "plain_text"} for a literal, {"value", "ref", "type": "env"} for a reference, whose value is empty or redacted.
  - allow_per_request_content_storage_override: boolean. Allow individual requests to override content storage via the x-bf-disable-content-logging header or context key. When false (default), per-request overrides are ignored.. Default: false
  - allow_per_request_raw_override: boolean. Allow individual requests to override raw request/response visibility via the x-bf-send-back-raw-request and x-bf-send-back-raw-response headers. When false (default), provider-level settings are authoritative and per-request overrides are ignored.. Default: false
  - enforce_auth_on_inference: boolean. Whether to enforce virtual key authentication on inference requests
  - extra_fields_placement: string. Where inference responses carry Bifrost's extra_fields metadata. 'body' (default) keeps the extra_fields object in the JSON body. 'headers' removes extra_fields from the body (and from every streaming chunk) and sends its scalar fields as x-bifrost-* response headers. In 'headers' mode the large and nested fields are dropped and not sent anywhere: raw_request, raw_response, routing_metadata, guardrail_debug, parse_errors, and on errors key_statuses, billed_usage and mcp_auth_required. Streaming responses only carry the fields known before the first chunk (routing identity, fallback index, cache lookup); per-chunk latency, chunk_index and final totals are dropped.. One of: body, headers. Default: "body"
