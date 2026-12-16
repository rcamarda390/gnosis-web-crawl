---
title: "Agent Gateway"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-2.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway.

Agent registrations, A2A protocol calls, push callbacks, and operation history

Operations: 30.

## GET /agents/a2a/{name}/.well-known/agent-card.json

Get gateway agent card

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. Returns the card with gateway interfaces and downstream security metadata. Unknown or disabled agents return 404. Responses require private cache revalidation.

Operation ID: agent_card_get. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

## GET /agents/a2a/{name}/.well-known/agent-card.json: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |

## GET /agents/a2a/{name}/.well-known/agent-card.json: responses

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

Response 401: Authentication required; empty body.

Response 404: Unknown or disabled agent; empty body.

## POST /agents/a2a/{name}/json-rpc

Call agent over JSON-RPC

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 JSON-RPC 2.0. SendStreamingMessage and SubscribeToTask return SSE. Protocol errors are JSON-RPC error envelopes; unsupported A2A-Version returns HTTP 200 with error code -32009. Unknown or disabled agents return an empty 404. gRPC is a separate listener advertised by the card when configured. SSE data events contain JSON-RPC response envelopes with A2A events.

Operation ID: agent_json_rpc_post. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

## POST /agents/a2a/{name}/json-rpc: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |

## POST /agents/a2a/{name}/json-rpc: request body

Required: yes.

Content type: application/json. Schema: A2AJSONRPCRequest
