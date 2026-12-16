---
title: "Agent Gateway: GET /agents/a2a/{name}/rest/tasks: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /agents/a2a/{name}/rest/tasks: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-7.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-9.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /agents/a2a/{name}/rest/tasks: responses.

## GET /agents/a2a/{name}/rest/tasks: responses

Response 200: Success

Content type: application/json. Schema: A2AListTasksResponse

- tasks: array of A2ATask, required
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
- totalSize: integer, required
- pageSize: integer, required
- nextPageToken: string, required

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## GET /agents/a2a/{name}/rest/tasks: responses (cont. 1)

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## GET /agents/a2a/{name}/rest/tasks/{taskId}

Get task

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_tasks_taskId_get. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

## GET /agents/a2a/{name}/rest/tasks/{taskId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| taskId | path | yes | string |  |
| historyLength | query | no | integer |  |
