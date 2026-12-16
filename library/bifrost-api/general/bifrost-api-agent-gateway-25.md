---
title: "Agent Gateway: POST /api/agents/inspect"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /api/agents/inspect."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-24.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-26.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /api/agents/inspect.

## POST /api/agents/inspect

Inspect agent card

Fetch and validate an upstream A2A v1 card without registering the agent. Returns interfaces, capabilities, skills, security requirements, and warnings. Discovery credentials are used only for this fetch and are sent as submitted, so masked placeholders are never replaced with stored values. To refetch the card of a saved agent, use POST /api/agents/{name}/inspect.

Operation ID: inspect_agent_post. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/agents/inspect: request body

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
