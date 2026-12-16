---
title: "Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-11.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-13.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel: parameters.

## POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| taskId | path | yes | string |  |

## POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel: responses

Response 200: Success

Content type: application/json. Schema: A2ATask

- id: string, required
- artifacts: array of A2AArtifact
  - artifactId: string, required
  - description: string
  - extensions: array of string
  - metadata: object, map of string to any
  - name: string
  - parts: array of A2APart, required
    - text: string
    - raw: string. Base64-encoded file bytes.
    - url: string
    - data: any
    - filename: string
    - mediaType: string
    - metadata: object, map of string to any
- contextId: string, required
- history: array of A2AMessage
  - messageId: string, required
  - contextId: string
  - extensions: array of string
  - metadata: object, map of string to any
  - parts: array of A2APart, required
    - (fields of A2APart listed above)
  - referenceTaskIds: array of string
  - role: string, required. One of: ROLE_USER, ROLE_AGENT, ROLE_UNSPECIFIED
  - taskId: string
- metadata: object, map of string to any
- status: A2ATaskStatus, required
  - message: A2AMessage
    - (fields of A2AMessage listed above)
  - state: string, required. One of: TASK_STATE_UNSPECIFIED, TASK_STATE_SUBMITTED, TASK_STATE_WORKING, TASK_STATE_INPUT_REQUIRED, TASK_STATE_COMPLETED, TASK_STATE_CANCELED, TASK_STATE_FAILED, TASK_STATE_REJECTED, TASK_STATE_AUTH_REQUIRED
  - timestamp: string (date-time)

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError
