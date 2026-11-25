---
title: "Plugins: Plugin Manifest Format"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins: Plugin Manifest Format."
relates_to:
  - by-subject/cline/customization/cline-customization-plugins.md
---

# Plugins

> Source: https://docs.cline.bot/customization/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugin Manifest Format.

## Plugin Manifest Format

For a repository or npm package to be installable as a Cline plugin, its package.json should include a cline field that declares plugin entry points:

```json theme={"system"}
{
  "name": "my-cline-plugin",
  "version": "1.0.0",
  "cline": {
    "plugins": [
      {
        "paths": ["./index.ts"],
        "capabilities": ["tools", "hooks"]
      }
    ]
  }
}
```

The cline.plugins array accepts:

| Format | Example |
| - | - |
| Object with paths array | { "paths": ["./src/plugin.ts"], "capabilities": ["tools"] } |
| Plain string | "./index.ts" |

Each path should point to a .ts or .js file that exports an AgentPlugin (either as the default export or a named export).

If no cline.plugins field is present, the installer falls back to auto-discovery: it looks for standard entry points, then recursively scans for .ts and .js files (skipping node_modules and .git).

### Host-Provided Dependencies

Dependencies under the @cline/ scope are provided by the host runtime. The installer automatically strips these from the plugin's dependency list before running npm install, so declare any @cline/* package your plugin imports as an optional peer dependency. The host currently provides @cline/sdk, @cline/core, @cline/agents, @cline/llms, and @cline/shared.

```json theme={"system"}
{
  "peerDependencies": {
    "@cline/sdk": "*"
  },
  "peerDependenciesMeta": {
    "@cline/sdk": {
      "optional": true
    }
  }
}
```

## Plugin Directory Structure

Plugins are stored in the plugins directory at two levels:

```
~/.cline/
  plugins/                     # Global plugins
    _installed/                # Managed by `cline plugin install`
      npm/                     # npm-sourced plugins
      git/                     # git-sourced plugins
      remote/                  # file URL-sourced plugins
      local/                   # local-sourced plugins

.cline/                        # Project root
  plugins/                     # Project-scoped plugins
```

Global plugins (~/.cline/plugins/) are available across all sessions. Project plugins (.cline/plugins/ in your repo) are available only when working in that project.

## Troubleshooting Plugins

When a plugin fails to load, Cline tells you which plugin failed and why instead of quietly dropping its tools:

* Starting a session prints a warning that names the plugin, the step that failed (import, setup, a hook, or a tool), and the error.
* cline config tools lists failed plugins under "Failed plugins". With --json, each one is an entry with "type": "plugin_failure" and an error object holding its phase and message.
* cline hub plugins shows the status of every plugin the hub loaded, its last error, and the sessions using it.

After fixing a plugin, reload it without restarting the hub:

```bash theme={"system"}
cline hub plugins --reload my-plugin
```

A plugin that keeps failing in hooks or tools is turned off for the rest of the hub's life until you reload it or change its file. One broken plugin doesn't stop other plugins or sessions.

## Writing Plugins

For a guide on building plugins with the SDK, see [Writing Plugins](https://docs.cline.bot/sdk/guides/writing-plugins.md). For the plugin API reference, see [SDK Plugins](by-subject/cline/sdk/cline-sdk-plugins.md).
