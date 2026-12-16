---
title: "Plugins: PUT /api/plugins/{name}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Plugins: PUT /api/plugins/{name}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-plugins.md
  - by-subject/bifrost-api/general/bifrost-api-plugins-2.md
---

# Plugins

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Plugins: PUT /api/plugins/{name}: request body.

## PUT /api/plugins/{name}: request body

Required: yes.

Content type: application/json. Schema: UpdatePluginRequest
Update plugin request

- enabled: boolean
- config: object
- path: string
- placement: string. Where the plugin runs relative to the built-in plugins. An empty string is treated as unset.. One of: , pre_builtin, post_builtin
- order: integer. Plugin execution order.

## PUT /api/plugins/{name}: responses

Response 200: Plugin updated successfully

Content type: application/json. Schema: object
Plugin operation response

- message: string
- plugin: Plugin. Plugin configuration
  - id: integer. Plugin ID (auto-generated)
  - name: string. Display name of the plugin (from config)
  - actualName: string. Actual plugin name from GetName() (used as map key in plugin status). Only populated for active plugins.
  - enabled: boolean
  - config: object
  - isCustom: boolean
  - path: string
  - placement: string. One of: pre_builtin, post_builtin, builtin
  - order: integer
  - status: object. Current plugin status including types array (only populated for active plugins)
    - name: string. Display name of the plugin
    - status: string. One of: active, error, disabled, loading, uninitialized, unloaded, loaded
    - logs: array of string
    - types: array of string. Plugin types indicating which interfaces the plugin implements
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - config_hash: string

Response 400: Bad request. Schema: BifrostError

Response 403: A non-builtin path was supplied and dashboard authentication is disabled or unconfigured (the request was not genuinely authenticated)

Response 404: Plugin not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/plugins/{name}

Delete a plugin

Removes a plugin from the configuration and stops it if running.

Operation ID: deletePlugin. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/plugins/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Plugin display name (the config field name, not the internal actualName from GetName()) |

### DELETE /api/plugins/{name}: responses

Response 200: Plugin deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 404: Plugin not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
