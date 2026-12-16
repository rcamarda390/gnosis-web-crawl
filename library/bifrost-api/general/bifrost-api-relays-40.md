---
title: "Relays: PUT /api/relays/{name}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: PUT /api/relays/{name}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-39.md
  - by-subject/bifrost-api/general/bifrost-api-relays-41.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: PUT /api/relays/{name}: responses (cont. 1).

## PUT /api/relays/{name}: responses (cont. 1)

- name: string, required. Served at /relay/{name}. Immutable once created.
- description: string
- base_url: string (uri), required. Upstream origin and base path every relayed request is pinned under. http or https, no query, fragment or user info.
- auth: RelayAuthConfig. How the relay presents its credential to the upstream.
  - (fields of RelayAuthConfig listed above)
- credential: RelayCredential. The one secret the relay signs in with. value is used by every auth type except aws_sigv4, which reads aws. Omit for auth.type: none. In responses every secret is redacted; an update that sends a redacted placeholder back keeps the stored value.
  - (fields of RelayCredential listed above)
- extra_headers: object, map of string to one of: string, object. Headers sent on every upstream request. A caller cannot replace them. Credential-bearing headers are redacted in responses.
  - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
  - variant 2: object. Resolved form, as returned by GET responses
    - value: string. Resolved value (redacted in GET responses for secret fields)
    - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
    - type: string. Source type of the value. One of: plain_text, env, vault
- network: RelayNetworkConfig. Timeouts and connection limits towards the upstream.
  - (fields of RelayNetworkConfig listed above)
- proxy_config: object. Outbound proxy for this relay. Omit to inherit the global proxy when it is enabled for inference.
  - type: string. One of: none, http, socks5, environment
  - url: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret

## PUT /api/relays/{name}: responses (cont. 2)

    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - username: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - password: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
