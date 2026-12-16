---
title: "Agent Gateway: GET /agents/a2a/{name}/rest/extendedAgentCard: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /agents/a2a/{name}/rest/extendedAgentCard: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-4.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-6.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /agents/a2a/{name}/rest/extendedAgentCard: responses.

## GET /agents/a2a/{name}/rest/extendedAgentCard: responses

Response 200: Success

Content type: application/json. Schema: A2AAgentCard

- supportedInterfaces: array of A2AAgentInterface, required
  - url: string, required
  - protocolBinding: string, required
  - tenant: string
  - protocolVersion: string, required
- capabilities: A2AAgentCapabilities, required
  - extensions: array of A2AAgentExtension
    - description: string
    - params: object, map of string to any
    - required: boolean
    - uri: string
  - pushNotifications: boolean
  - streaming: boolean
  - extendedAgentCard: boolean
- defaultInputModes: array of string, required
- defaultOutputModes: array of string, required
- description: string, required
- documentationUrl: string
- iconUrl: string
- name: string, required
- provider: A2AAgentProvider
  - organization: string, required
  - url: string, required
- securityRequirements: array of object
  - schemes: object, map of string to array of string, required
- securitySchemes: object, map of string to object
- signatures: array of A2AAgentCardSignature
  - header: object, map of string to any
  - protected: string, required
  - signature: string, required
- skills: array of A2AAgentSkill, required
  - description: string, required
  - examples: array of string
  - id: string, required
  - inputModes: array of string
  - name: string, required
  - outputModes: array of string
  - securityRequirements: array of object
    - schemes: object, map of string to array of string, required
  - tags: array of string, required
- version: string, required

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## GET /agents/a2a/{name}/rest/extendedAgentCard: responses (cont. 1)

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## POST /agents/a2a/{name}/rest/message:send

Send message

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_message_send_post. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

## POST /agents/a2a/{name}/rest/message:send: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
