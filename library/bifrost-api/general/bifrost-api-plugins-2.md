---
title: "Plugins: GET /api/plugins/builtins"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Plugins: GET /api/plugins/builtins."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-plugins.md
  - by-subject/bifrost-api/general/bifrost-api-plugins-3.md
---

# Plugins

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#plugins · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Plugins: GET /api/plugins/builtins.

## GET /api/plugins/builtins

List built-in plugin names

Returns the canonical list of built-in plugin names available in this Bifrost build.
Use this to discover which plugins can be enabled without supplying a custom binary.

Operation ID: listBuiltinPlugins. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/plugins/builtins: responses

Response 200: Built-in plugin names retrieved successfully

Content type: application/json. Schema: object

- plugins: array of string. Canonical names of built-in plugins

Response 500: Internal server error. Schema: BifrostError

## GET /api/plugins/loaded

List loaded plugin names

Returns the names of all plugins currently loaded at runtime, whose spans an
observability connector can filter.

Operation ID: listLoadedPlugins. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/plugins/loaded: responses

Response 200: Loaded plugin names retrieved successfully

Content type: application/json. Schema: object

- plugins: array of string. Names of the plugins loaded at runtime

Response 500: Internal server error. Schema: BifrostError

## GET /api/plugins/{name}

Get a specific plugin

Returns the configuration for a specific plugin.
The response includes the plugin status with types array showing which interfaces
the plugin implements (llm, mcp, http). The actualName field shows the plugin name
from GetName() (used as the map key), which may differ from the display name (name).

Operation ID: getPlugin. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/plugins/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Plugin display name (the config field name, not the internal actualName from GetName()) |

### GET /api/plugins/{name}: responses

Response 200: Successful response

Content type: application/json. Schema: Plugin
Plugin configuration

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

Response 404: Plugin not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/plugins/{name}

Update a plugin

Updates a plugin's configuration. Will reload or stop the plugin based on enabled status.
The response actualName field shows the plugin name from GetName() (used as the map key),
which may differ from the display name (name).
Setting path on a non-builtin plugin loads native code (a .so, via dlopen) into the
gateway process and requires genuine admin authentication - it is refused with 403 if
dashboard authentication is disabled or unconfigured, even though other management
endpoints remain reachable in that state. Only http/https URLs are fetched for
remote paths, and by default only ones resolving to a public address; private,
loopback, link-local, and CGNAT addresses are additionally allowed if explicitly
listed in the deploy-time server.plugin_download_private_allowlist config. Local
filesystem paths are unaffected.

Operation ID: updatePlugin. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/plugins/{name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| name | path | yes | string | Plugin display name (the config field name, not the internal actualName from GetName()) |
