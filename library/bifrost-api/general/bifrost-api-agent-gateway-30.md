---
title: "Agent Gateway: GET /api/agents/{name}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/{name}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-29.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-31.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/{name}: responses (cont. 2).

## GET /api/agents/{name}: responses (cont. 2)

      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - client_key_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
- runtime_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
  - (fields of AgentUpstreamAuth listed above)
- credential_origins: array of string. Additional origins permitted for all runtime requests and their credentials. The card origin is permitted automatically.
- virtual_key_ids: array of string. Virtual key IDs granted access to the agent. Empty and duplicate IDs are rejected.
- created_at: string (date-time), required
- updated_at: string (date-time), required

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/agents/{name}

Replace agent

Replace the full registration. agent_card_url and enabled must be supplied. Omitted optional fields are cleared. A masked secret placeholder preserves its stored value.

Operation ID: agent_put. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/agents/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |

## PUT /api/agents/{name}: request body

Required: yes.

Content type: application/json. Schema: AgentUpdateRequest
Full replacement. Omitted optional fields are cleared. Masked credential placeholders preserve stored secrets.
