---
title: "Plugins Overview"
category: sdk
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/sdk/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins Overview."
relates_to:
  - by-subject/cline/sdk/cline-sdk-plugins-2.md
---

# Plugins Overview

> Source: https://docs.cline.bot/sdk/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins Overview.

> Learn what plugins are, their benefits, and how they extend agent behavior.

Plugins are packages of reusable agent capabilities. They let you bundle tools, lifecycle hooks, commands, and configuration into a single module that can be shared across projects or published for others to use.

## Benefits of Plugins

| Benefit | Description |
| - | - |
| Modularity | Encapsulate related tools and hooks in a single unit. No more scattered logic. |
| Reusability | Share plugins across agents, projects, or teams. Publish to npm or distribute via git. |
| Packaging | Bundle tools, hooks, commands, message builders, and providers together. |
| Observability | Hook into every stage of the agent lifecycle — run start/end, model calls, tool calls, errors. |
| Composability | Combine multiple plugins in a single agent. Each plugin handles its own domain. |

## Extension Glossary

| Extension point | What it does |
| - | - |
| Tool | Lets the model call an action (query a DB, call an API, etc.) |
| Command | Register slash commands to allow actions to be manually triggered |
| Hook | Runs lifecycle logic or policy checks at specific stages |
| Rules | Prompts that steer the agent and will be included in every session |
| Events | Register external events that will trigger agent actions |
| Plugin | Packages tools, hooks, commands, rules, and automation events together |

| If you need to... | Use a... |
| - | - |
| Allow the model to query a database, call an API, run a domain action | Tool |
| Register a user triggered action (slash command) | Command |
| Log runs, collect metrics, enforce policy | Hook handler |
| Block dangerous tool calls | Hook or approval policy |
| Provide consistent guidance to the model via prompts | Rule |
| Trigger agent action on an external event (new PR, Slack message, etc) | Event |
| Bundle several tools into a reusable module | Plugin |

## What is a Plugin?

A plugin is an AgentPlugin — an object that implements the SDK's extension interface. It can register tools, hook into agent lifecycle events, and provide configuration defaults.

```typescript theme={"system"}
import { type AgentPlugin } from "@cline/sdk"

const myPlugin: AgentPlugin = {
  name: "my-plugin",
  manifest: {
    capabilities: ["tools", "hooks"],
  },
  setup(api, ctx) {
    // Register tools, commands, providers via api.registerTool(), etc.
  },
  hooks: {
    beforeTool(context) {
      // Observe or audit tool calls before they execute
    },
    afterRun(context) {
      // Log metrics, cleanup, notify after a run completes
    },
  },
}
```

Hooks are defined inside the hooks object, not directly on the extension. The available lifecycle hooks are beforeRun, afterRun, beforeModel, afterModel, beforeTool, afterTool, and onEvent.

## Next Steps

Register with ClineCore:

```typescript theme={"system"}
await cline.start({
  prompt: "Analyze customer records",
  config: {
    // ...model/runtime config
    extensions: [databasePlugin],
  },
})
```

## File-Based Plugins

ClineCore supports plugin module paths via pluginPaths in session config:

```typescript theme={"system"}
await cline.start({
  prompt: "Analyze this project",
  config: {
    // ...model/runtime config
    pluginPaths: ["/absolute/path/to/plugin.ts"],
  },
})
```

Plugin files export an AgentPlugin.
