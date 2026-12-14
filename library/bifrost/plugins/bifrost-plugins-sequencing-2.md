---
title: "Plugin Sequencing: Configuration (cont. 1)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/sequencing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Plugin Sequencing: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-sequencing.md
  - by-subject/bifrost/plugins/bifrost-plugins-sequencing-3.md
---

# Plugin Sequencing

> Source: https://docs.getbifrost.ai/plugins/sequencing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Plugin Sequencing: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> Update a plugin's placement and order using the update endpoint:
>
> > [!NOTE]
> >
> > Setting path on a non-builtin plugin loads native code into the gateway process, so it
> > requires an authenticated admin session even if [dashboard authentication](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md)
> > is otherwise disabled. A remote (http/https) path is only fetched if it resolves to a
> > public address - loopback, private, and link-local destinations are refused. The same rule
> > covers a built-in plugin's outbound endpoints (the OTEL collector_url and metrics_endpoint,
> > the telemetry push_gateway_url) and any env. or vault. reference in its config: setting or
> > changing one through the API needs an authenticated admin session, since the plugin resolves
> > such references from the gateway's own environment and sends the values to that endpoint.
> > Requests that keep the stored values, remove them, or edit other fields are not affected, and
> > neither is provisioning through config.json.
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/plugins/my-plugin \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer <admin-session-token>" \
>   -d '{
>     "enabled": true,
>     "path": "/path/to/my-plugin.so",
>     "placement": "pre_builtin",
>     "order": 0
>   }'
> ```
>
> Response:
>
> ```json theme={null}
> {
>   "message": "Plugin updated successfully",
>   "plugin": {
>     "name": "my-plugin",
>     "enabled": true,
>     "isCustom": true,
>     "path": "/path/to/my-plugin.so",
>     "placement": "pre_builtin",
>     "order": 0,
>     "status": {
>       "status": "active"
>     }
>   }
> }
> ```
>
> You can also set placement when creating a plugin:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/plugins \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "my-plugin",
>     "enabled": true,
>     "path": "/path/to/my-plugin.so",

## Configuration (cont. 2)

>     "placement": "pre_builtin",
>     "order": 0
>   }'
> ```

> [tab] config.json
>
> Set placement and order on each plugin in the plugins array:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "auth-validator",
>       "enabled": true,
>       "path": "/plugins/auth-validator.so",
>       "placement": "pre_builtin",
>       "order": 0
>     },
>     {
>       "name": "request-enricher",
>       "enabled": true,
>       "path": "/plugins/request-enricher.so",
>       "placement": "pre_builtin",
>       "order": 1
>     },
>     {
>       "name": "response-logger",
>       "enabled": true,
>       "path": "/plugins/response-logger.so",
>       "placement": "post_builtin",
>       "order": 0
>     }
>   ]
> }
> ```
>
> | Field | Type | Required | Default | Description |
> | - | - | - | - | - |
> | placement | string | No | post_builtin | "pre_builtin" or "post_builtin". Controls whether the plugin runs before or after built-in plugins. |
> | order | integer | No | 0 | Position within the placement group. Lower values execute earlier. |

## When to use each placement

### pre_builtin - run before built-in plugins

Use this when your plugin needs to:

* Validate or authenticate requests before any built-in processing
* Enrich requests with data that built-in plugins should see (e.g., injecting headers or metadata)
* Short-circuit requests before they reach governance checks or telemetry

### post_builtin (default) - run after built-in plugins

Use this when your plugin needs to:

* Transform responses after all built-in processing is complete
* Log or analyze the final request/response (after governance, telemetry, etc.)
* Add custom headers or modify the response before it reaches the client

> [!TIP]
>
> When in doubt, use the default post_builtin placement. Most custom plugins - logging, analytics, response transformations - work best after built-in plugins have finished their processing.
