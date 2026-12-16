---
title: "Agent Gateway: POST /api/agents: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /api/agents: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-15.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-17.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /api/agents: request body (cont. 2).

## POST /api/agents: request body (cont. 2)

      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - client_key_pem: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
- runtime_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
  - (fields of AgentUpstreamAuth listed above)
- credential_origins: array of string. Additional HTTP(S) origins permitted for runtime requests, including configured credentials, caller-provided upstream headers, forwarded Bifrost credentials, and TLS client certificates. Every runtime endpoint must pass this policy. The card origin is permitted automatically. Include scheme and optional port; paths, userinfo, queries, and fragments are forbidden. Private destinations also need permission in a2a_private_allowlist. Nonempty values require dashboard authentication.
- virtual_key_ids: array of string. Virtual key IDs granted access to the agent. Empty and duplicate IDs are rejected.

## POST /api/agents: responses

Response 201: Success

Content type: application/json. Schema: AgentRegistrationView
Persisted registration with upstream secret values redacted.

## POST /api/agents: responses (cont. 1)

- name: string, required
- agent_card_url: string, required. Absolute HTTP(S) Agent Card URL without URL user information.
- enabled: boolean, required
- allow_by_default: boolean, required. Allow any valid virtual key to access this agent without an explicit grant.
- forward_accepted_credential: boolean, required. Forward the credential accepted by Bifrost to the upstream agent.
- forward_accepted_credential_overrides_auth: boolean, required. Allow the forwarded credential to override configured upstream authentication.
- discovery_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
  - (fields of AgentUpstreamAuth listed above)
- runtime_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
  - (fields of AgentUpstreamAuth listed above)
- credential_origins: array of string. Additional origins permitted for all runtime requests and their credentials. The card origin is permitted automatically.
- virtual_key_ids: array of string. Virtual key IDs granted access to the agent. Empty and duplicate IDs are rejected.
