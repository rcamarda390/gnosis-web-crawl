---
title: "Agent Gateway: POST /api/agents/{name}/inspect: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /api/agents/{name}/inspect: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-34.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /api/agents/{name}/inspect: responses (cont. 1).

## POST /api/agents/{name}/inspect: responses (cont. 1)

- card: A2AAgentCard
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
- name: string
- description: string
- version: string
- provider: string
- provider_url: string
- documentation_url: string
- icon_url: string
- interfaces: array of AgentInspectedAgentInterface
  - url: string, required
  - protocol_binding: string, required
  - protocol_version: string, required
  - tenant: string
- capabilities: object, map of string to boolean, required
- default_input_modes: array of string

## POST /api/agents/{name}/inspect: responses (cont. 2)

- default_output_modes: array of string
- skills: array of AgentInspectedAgentSkill
  - id: string, required
  - name: string, required
  - description: string
  - tags: array of string
  - examples: array of string
  - input_modes: array of string
  - output_modes: array of string
  - security_requirements: array of array of string
- extensions: array of AgentInspectedAgentExtension
  - uri: string, required
  - description: string
  - required: boolean
  - params: object, map of string to any
- signature_count: integer, required
- security_schemes: array of AgentInspectedSecurityScheme, required
  - name: string, required
  - type: string, required
  - description: string
  - in: string
  - header: string
  - scheme: string
  - bearer_format: string
  - authorization_url: string
  - token_url: string
  - scopes: array of string
- security_requirements: array of array of string, required
- warnings: array of string

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
