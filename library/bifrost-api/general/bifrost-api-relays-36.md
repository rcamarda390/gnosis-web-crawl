---
title: "Relays: PUT /api/relays/{name}: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-35.md
  - by-subject/bifrost-api/general/bifrost-api-relays-37.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: request body (cont. 3).

## PUT /api/relays/{name}: request body (cont. 3)

    - role_arn: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - external_id: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - session_name: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
- extra_headers: object, map of string to one of: string, object. Headers sent on every upstream request. A caller cannot replace them. Credential-bearing headers are redacted in responses.
  - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
  - variant 2: object. Resolved form, as returned by GET responses
    - value: string. Resolved value (redacted in GET responses for secret fields)
    - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values

## PUT /api/relays/{name}: request body (cont. 4)

    - type: string. Source type of the value. One of: plain_text, env, vault
- network: RelayNetworkConfig. Timeouts and connection limits towards the upstream.
  - timeout_seconds: integer. Whole-response timeout for buffered calls.. Default: 60
  - stream_idle_timeout_in_seconds: integer. Longest silence allowed between stream chunks.. Default: 60
  - max_conns_per_host: integer. Default: 5000
  - insecure_skip_verify: boolean. Skip upstream TLS certificate verification.
  - ca_cert_pem: string. Extra CA certificate (PEM) to trust for the upstream.
- proxy_config: object. Outbound proxy for this relay. Omit to inherit the global proxy when it is enabled for inference.
  - type: string. One of: none, http, socks5, environment
  - url: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - username: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
