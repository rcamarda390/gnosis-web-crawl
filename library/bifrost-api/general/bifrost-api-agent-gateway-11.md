---
title: "Agent Gateway: GET /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-10.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-12.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: parameters.

## GET /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| taskId | path | yes | string |  |
| configId | path | yes | string |  |

## GET /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: responses

Response 200: Success

Content type: application/json. Schema: A2APushConfig

- tenant: string
- taskId: string, required
- id: string
- authentication: A2APushAuthInfo
  - credentials: string
  - scheme: string, required
- token: string
- url: string, required

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## DELETE /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}

Delete task push configuration

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_tasks_taskId_pushNotificationConfigs_configId_delete. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.

### DELETE /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
| A2A-Version | header | no | string | A2A v1 only. Omit to use the SDK default, or provide a 1.x version. |
| A2A-Extensions | header | no | string | A2A extension URIs requested by the client. |
| taskId | path | yes | string |  |
| configId | path | yes | string |  |

### DELETE /agents/a2a/{name}/rest/tasks/{taskId}/pushNotificationConfigs/{configId}: responses

Response 200: Configuration deleted; empty body.

Response 400: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 401: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 403: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 404: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 500: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

Response 501: A2A REST error. A missing or disabled agent may return an empty 404.. Schema: A2ARESTError

## POST /agents/a2a/{name}/rest/tasks/{taskId}:cancel

Cancel task

Accepts a Bifrost virtual key in x-bf-vk, Authorization: Bearer, x-api-key, or x-goog-api-key. Authentication is required when enforce_auth_on_inference is enabled. An explicitly supplied invalid key is rejected even when authentication is optional. Access remains subject to agent grants and governance policy. A2A v1 HTTP+JSON binding. Errors use the A2A REST error envelope. Unknown or disabled agents return an empty 404.

Operation ID: agent_rest_tasks_taskId_cancel_post. Auth: VirtualKeyAuth or VirtualKeyBearerAuth or VirtualKeyApiKeyAuth or VirtualKeyGoogleAuth or none.
