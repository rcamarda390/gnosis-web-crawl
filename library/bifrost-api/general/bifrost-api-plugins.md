---
title: "Plugins"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Plugins."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-plugins-2.md
---

# Plugins

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Plugins.

Plugin management endpoints

Operations: 7.

## GET /api/plugins

List all plugins

Returns a list of all plugins with their configurations and status.
The actualName field contains the plugin name from GetName() (used as the map key),
while name contains the display name from the configuration.
The types array in the status shows which interfaces the plugin implements (llm, mcp, http).

Operation ID: listPlugins. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/plugins: responses

Response 200: Successful response

Content type: application/json. Schema: ListPluginsResponse
List plugins response

- plugins: array of Plugin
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
- count: integer

Response 500: Internal server error. Schema: BifrostError

## POST /api/plugins

Create a new plugin

Creates a new plugin with the specified configuration.
Setting path on a non-builtin plugin loads native code (a .so, via dlopen) into the
gateway process and requires genuine admin authentication - it is refused with 403 if
dashboard authentication is disabled or unconfigured, even though other management
endpoints remain reachable in that state. Only http/https URLs are fetched for
remote paths, and by default only ones resolving to a public address; private,
loopback, link-local, and CGNAT addresses are additionally allowed if explicitly
listed in the deploy-time server.plugin_download_private_allowlist config. Local
filesystem paths are unaffected.

Operation ID: createPlugin. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/plugins: request body

Required: yes.

Content type: application/json. Schema: CreatePluginRequest
Create plugin request

- name: string, required
- enabled: boolean
- config: object
- path: string
- placement: string. Where the plugin runs relative to the built-in plugins. An empty string is treated as unset.. One of: , pre_builtin, post_builtin
- order: integer. Plugin execution order.

## POST /api/plugins: responses

Response 201: Plugin created successfully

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

Response 409: Plugin already exists. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
