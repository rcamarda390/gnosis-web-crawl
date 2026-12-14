---
title: "Plugins: Plugin Array Structure (cont. 5)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Plugins: Plugin Array Structure (cont. 5)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins-3.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Plugins: Plugin Array Structure (cont. 5).

## Plugin Array Structure (cont. 5)

> [tab] Datadog
>
> ### Datadog
>
> > [!NOTE]
> >
> > Datadog is an enterprise-only plugin and is silently ignored in OSS builds.
>
> Sends APM traces and metrics to a Datadog Agent.
>
> | Field | Default | Description |
> | - | - | - |
> | config.agent_addr | "localhost:8126" | Datadog Agent address for APM traces |
> | config.service_name | "bifrost" | Service name in Datadog |
> | config.env | - | Environment tag (e.g. "production", "staging") |
> | config.version | - | Service version tag |
> | config.enable_traces | true | Enable APM trace collection |
> | config.custom_tags | {} | Additional key/value tags for all traces and metrics |
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "datadog",
>       "enabled": true,
>       "config": {
>         "agent_addr": "datadog-agent:8126",
>         "service_name": "bifrost",
>         "env": "production",
>         "enable_traces": true,
>         "custom_tags": {
>           "team": "platform",
>           "region": "us-east-1"
>         }
>       }
>     }
>   ]
> }
> ```

## Custom / Dynamic Plugins

Load a custom Go plugin binary or WASM plugin at startup using the path field. Custom plugins must implement one of the Bifrost plugin interfaces.

```json theme={null}
{
  "plugins": [
    {
      "name": "my-custom-auth",
      "enabled": true,
      "path": "/app/plugins/my-custom-auth.so",
      "config": {
        "auth_endpoint": "env.AUTH_SERVICE_URL"
      }
    }
  ]
}
```

WASM plugin:

```json theme={null}
{
  "plugins": [
    {
      "name": "my-wasm-plugin",
      "enabled": true,
      "path": "/app/plugins/my-plugin.wasm",
      "config": {}
    }
  ]
}
```

See [Writing Go Plugins](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md) for new plugin development. The [WASM plugin guide](by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md) is deprecated and retained for existing deployments while webhook-based plugins are being added.

Placement and ordering (DB-backed only):

In DB-backed mode, plugin metadata such as placement and order can be managed via config sync and DB/UI workflows:

| placement | When it runs |
| - | - |
| pre_builtin | Before all built-in plugins |
| builtin | Alongside built-in plugins (by order) |
| post_builtin | After all built-in plugins (default) |

Within a placement group, lower order values run earlier.
