---
title: "Agent Gateway: PUT /api/agents/{name}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: PUT /api/agents/{name}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-32.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-34.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: PUT /api/agents/{name}: responses (cont. 2).

## PUT /api/agents/{name}: responses (cont. 2)

- created_at: string (date-time), required
- updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/agents/{name}

Delete agent

Remove the registration and its virtual key grants.

Operation ID: agent_delete. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/agents/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |

### DELETE /api/agents/{name}: responses

Response 204: Success

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/agents/{name}/inspect

Inspect saved agent card

Refetch and validate the upstream A2A v1 card of a saved agent without changing its registration. Takes the same body as POST /api/agents/inspect. A masked credential placeholder in discovery_auth, as returned by GET /api/agents/{name}, is replaced with the stored value before the fetch.

Operation ID: inspect_saved_agent_post. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/agents/{name}/inspect: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |

## POST /api/agents/{name}/inspect: request body

Required: yes.

Content type: application/json. Schema: AgentInspectRequest

- agent_card_url: string, required
- discovery_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
  - type: string, required. One of: none, headers, oauth
  - headers: object, map of string to one of: string, object
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - oauth: AgentUpstreamOAuthConfig
    - provider_url: string
    - discovery_url: string
    - token_url: string
    - client_id: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
