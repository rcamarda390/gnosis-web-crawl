---
title: "Relays: GET /api/relays: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relays: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-12.md
  - by-subject/bifrost-api/general/bifrost-api-relays-14.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relays: responses (cont. 1).

## GET /api/relays: responses (cont. 1)

- relays: array of Relay, required
  - name: string, required. Served at /relay/{name}. Immutable once created.
  - description: string
  - base_url: string (uri), required. Upstream origin and base path every relayed request is pinned under. http or https, no query, fragment or user info.
  - auth: RelayAuthConfig. How the relay presents its credential to the upstream.
    - type: string, required. bearer sends Authorization: Bearer <value>; header sends <header_name>: <value_prefix><value>; query appends ?<query_param>=<value>; basic sends Authorization: Basic base64(<value>) where the value is user:password; aws_sigv4 signs the request with credential.aws; none injects nothing.. One of: bearer, header, query, basic, aws_sigv4, none. Default: "bearer"
    - header_name: string. Required for header. The header that carries the key.
    - query_param: string. Required for query. The query parameter that carries the key.
    - value_prefix: string. For header. Literal prefix placed before the key value.
    - aws: RelayAWSAuthConfig. SigV4 settings for aws_sigv4. The signing region is credential.aws.region.
      - service: string, required. SigV4 signing name, for example textract or translate.
  - credential: RelayCredential. The one secret the relay signs in with. value is used by every auth type except aws_sigv4, which reads aws. Omit for auth.type: none. In responses every secret is redacted; an update that sends a redacted placeholder back keeps the stored value.
    - value: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses

## GET /api/relays: responses (cont. 2)

    - aws: RelayAWSCredential. AWS credential for aws_sigv4. Static keys, or a role to assume.
      - access_key: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - secret_key: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - session_token: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - region: one of: string, object, required. Signing region. Required.
      - role_arn: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - external_id: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - session_name: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
