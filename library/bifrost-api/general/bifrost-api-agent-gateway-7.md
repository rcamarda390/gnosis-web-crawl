---
title: "Agent Gateway: POST /agents/a2a/{name}/rest/message:stream: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /agents/a2a/{name}/rest/message:stream: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-6.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-8.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /agents/a2a/{name}/rest/message:stream: request body.

## POST /agents/a2a/{name}/rest/message:stream: request body

Required: yes.

Content type: application/json. Schema: A2ASendMessageRequest

- tenant: string
- configuration: A2ASendMessageConfig
  - acceptedOutputModes: array of string
  - returnImmediately: boolean
  - historyLength: integer
  - taskPushNotificationConfig: A2APushConfig
    - tenant: string
    - taskId: string, required
    - id: string
    - authentication: A2APushAuthInfo
      - credentials: string
      - scheme: string, required
    - token: string
    - url: string, required
- message: A2AMessage, required
  - messageId: string, required
  - contextId: string
  - extensions: array of string
  - metadata: object, map of string to any
  - parts: array of A2APart, required
    - text: string
    - raw: string. Base64-encoded file bytes.
    - url: string
    - data: any
    - filename: string
    - mediaType: string
    - metadata: object, map of string to any
  - referenceTaskIds: array of string
  - role: string, required. One of: ROLE_USER, ROLE_AGENT, ROLE_UNSPECIFIED
  - taskId: string
- metadata: object, map of string to any

## POST /agents/a2a/{name}/rest/message:stream: responses

Response 200: SSE stream. Each data event contains an A2A event; failures after streaming starts are sent in the stream.

Content type: text/event-stream. Schema: string

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## GET /agents/a2a/{name}/rest/tasks

List tasks

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_tasks_get. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

## GET /agents/a2a/{name}/rest/tasks: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| contextId | query | no | string |  |
| status | query | no | string |  |
| pageSize | query | no | integer |  |
| pageToken | query | no | string |  |
| historyLength | query | no | integer |  |
| statusTimestampAfter | query | no | string |  |
| includeArtifacts | query | no | boolean |  |
