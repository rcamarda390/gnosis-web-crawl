---
title: "Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-12.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-14.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe.

## POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe

Subscribe to task

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_tasks_taskId_subscribe_post. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

### POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| taskId | path | yes | string |  |

### POST /agents/a2a/{name}/rest/tasks/{taskId}:subscribe: responses

Response 200: SSE stream. Each data event contains an A2A event; failures after streaming starts are sent in the stream.

Content type: text/event-stream. Schema: string

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## GET /api/agents

List agents

List all registrations, including disabled agents. Upstream credentials are redacted.

Operation ID: agents_get. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/agents: responses

Response 200: Success

Content type: application/json. Schema: object

- agents: array of AgentRegistrationView
  - name: string, required
  - agent_card_url: string, required. Absolute HTTP(S) Agent Card URL without URL user information.
  - enabled: boolean, required
  - allow_by_default: boolean, required. Allow any valid virtual key to access this agent without an explicit grant.
  - forward_accepted_credential: boolean, required. Forward the credential accepted by Bifrost to the upstream agent.
  - forward_accepted_credential_overrides_auth: boolean, required. Allow the forwarded credential to override configured upstream authentication.
  - discovery_auth: AgentUpstreamAuth. Shared upstream authentication. Header auth requires nonempty headers. OAuth uses client credentials and requires client_id, client_secret, and a token, discovery, or provider URL. Interactive OAuth is not supported. Using environment or vault secret references requires dashboard authentication for card inspection, creation, and updates. Operator declarations in config.json may use these references. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication.
    - type: string, required. One of: none, headers, oauth
    - headers: object, map of string to one of: string, object
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - oauth: AgentUpstreamOAuthConfig
      - provider_url: string
      - discovery_url: string
      - token_url: string
      - client_id: one of: string, object, required. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
