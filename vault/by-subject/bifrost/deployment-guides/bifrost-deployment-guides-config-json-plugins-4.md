---
title: "Plugins: Custom / Dynamic Plugins"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Custom / Dynamic Plugins."
relates_to: ["bifrost-deployment-guides-config-json-plugins", "bifrost-deployment-guides-config-json-plugins-3"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Custom / Dynamic Plugins.

## Custom / Dynamic Plugins

Load a custom Go plugin binary or WASM plugin at startup using the `path` field. Custom plugins must implement one of the Bifrost plugin interfaces.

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

**WASM plugin:**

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

See [Writing Go Plugins](/plugins/writing-go-plugin) for new plugin development. The [WASM plugin guide](/plugins/writing-wasm-plugin) is deprecated and retained for existing deployments while webhook-based plugins are being added.

**Placement and ordering (DB-backed only):**

In DB-backed mode, plugin metadata such as `placement` and `order` can be managed via config sync and DB/UI workflows:

| `placement` | When it runs |
| - | - |
| `pre_builtin` | Before all built-in plugins |
| `builtin` | Alongside built-in plugins (by `order`) |
| `post_builtin` | After all built-in plugins (default) |

Within a placement group, lower `order` values run earlier.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
