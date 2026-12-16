---
title: "Agent Gateway: GET /api/agents/push-configs"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Agent Gateway: GET /api/agents/push-configs."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-27.md
  - by-subject/bifrost-api/general/bifrost-api-agent-gateway-29.md
---

# Agent Gateway

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#agent-gateway · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent Gateway: GET /api/agents/push-configs.

## GET /api/agents/push-configs

List stored push configurations

List downstream callback configurations. Notification tokens and callback authentication credentials are never returned.

Operation ID: agent_push_configs_get. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/agents/push-configs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| agent_names | query | no | string | Comma-separated agent names. |
| task_id | query | no | string |  |
| config_id | query | no | string |  |
| url | query | no | string |  |
| limit | query | no | integer | Page size. Nonpositive values default to 25; values above 100 are clamped to 100 without an error. Page with offset until offset >= total_count. Default: 25 |
| offset | query | no | integer | Page offset. Negative values are clamped to zero. Default: 0 |

### GET /api/agents/push-configs: responses

Response 200: Success

Content type: application/json. Schema: object

- push_configs: array of AgentPushConfigView
  - agent_name: string, required
  - task_id: string, required
  - config_id: string, required
  - tenant: string
  - url: string, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- agent_names: array of string
- count: integer
- total_count: integer
- limit: integer
- offset: integer

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/agents/push-configs/{agent}/{task}/{config}

Delete stored push configuration

Delete one downstream callback configuration by agent, task, and configuration ID.

Operation ID: agent_push_config_delete. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/agents/push-configs/{agent}/{task}/{config}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| agent | path | yes | string |  |
| task | path | yes | string |  |
| config | path | yes | string |  |

### DELETE /api/agents/push-configs/{agent}/{task}/{config}: responses

Response 204: Success

Response 400: Bad request. Schema: BifrostError

Response 401: Unauthorized — missing or invalid credentials. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/agents/{name}

Get agent

Read a registration with secret values redacted.

Operation ID: agent_get. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/agents/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string |  |
