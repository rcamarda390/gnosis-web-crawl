---
title: "Agent Gateway: GET /api/agents: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-13.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-15.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents: responses (cont. 1).

## GET /api/agents: responses (cont. 1)

      - client_secret: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - scopes: array of string
      - resource: string
    - security_schemes: array of string
    - advanced: boolean
    - tls: AgentUpstreamTLSConfig
      - insecure_skip_verify: boolean
      - ca_cert_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - client_cert_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - client_key_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
  - runtime_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.

## GET /api/agents: responses (cont. 2)

    - (fields of AgentUpstreamAuth listed above)
  - credential_origins: array of string. Additional origins permitted for all runtime requests and their credentials. The card origin is permitted automatically.
  - virtual_key_ids: array of string. Virtual key IDs granted access to the agent. Empty and duplicate IDs are rejected.
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- count: integer

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/agents

Register agent

Fetch and validate an upstream A2A v1 Agent Card, then persist the registration. Enabled defaults to true. Uses management authentication.

Operation ID: agents_post. Auth: ManagementBearerAuth or BasicAuth.
