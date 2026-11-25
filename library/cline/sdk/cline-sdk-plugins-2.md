---
title: "Plugins Overview: How Plugins Run"
category: sdk
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/sdk/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins Overview: How Plugins Run."
relates_to:
  - by-subject/cline/sdk/cline-sdk-plugins.md
  - by-subject/cline/sdk/cline-sdk-plugins-3.md
---

# Plugins Overview

> Source: https://docs.cline.bot/sdk/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins Overview: How Plugins Run.

## How Plugins Run

By default each plugin runs in its own worker thread, one per session, inside the host's runtime. Module-level state is never shared between sessions, no separate node or bun process is started (plugins work in the compiled CLI, the hub, and the desktop app without a runtime on PATH), and a plugin can use the host runtime's globals, such as Bun under the Bun-built hub.

A worker contains its plugin's failures:

* A plugin stuck in a loop is stopped at its timeout; the next call starts a fresh worker.
* An uncaught error, an unhandled rejection, or process.exit() ends only that plugin's worker. The plugin is marked failed and turned off, like any other fatal plugin error, and the hub and other plugins keep running.
* Plugin console.log and stdout output are discarded, so they cannot corrupt --json output or a JSON-RPC stream. Use ctx.logger.

Values passed to and returned from a plugin cross a thread boundary, so they must be plain data; functions are dropped. process.cwd() reports the session's directory, but relative file paths resolve against the host's, so use ctx.cwd. Workers share the host's memory limit, environment snapshot, and native addons: this is crash isolation, not a security boundary.

Plugin code never runs on the host's main thread. One other mode is available as an opt-in through CLINE_PLUGIN_MODE (or mode on resolveAndLoadAgentPlugins):

* sandbox: the previous per-session subprocess sandbox. A compiled Cline CLI uses its embedded Bun runtime; other hosts need node or bun on PATH when the host isn't node or bun itself, and this mode does not apply the per-session plugin policy or report plugin status.

## How Plugins Run (cont. 1)

Both modes need Core's complete plugin runtime. An SDK host that bundles @cline/core should ship dist/plugin-runtime beside its bundle, or point CLINE_PLUGIN_RUNTIME_DIR at that directory. It includes the bootstrap and SDK package exports used by plugins. Compiled CLI binaries read this artifact directly from their embedded read-only filesystem, without installing SDK packages into each plugin directory. Hosts without a bootstrap fail closed with PluginBootstrapMissingError; plugin code never falls back to the host's main thread.

Plugins are bound to a session when it starts. Adding, editing, or reloading a plugin affects only sessions started afterwards; running sessions keep the plugins and code they started with. Every new session imports the plugin fresh, so any change is picked up; cline hub plugins --reload <plugin> re-checks it and clears a failed status.

## Choosing Plugins per Session

Pass a plugins policy when you start a session. It's shaped like toolPolicies: "*" sets the default, and named entries override it for one plugin. Plugins are enabled unless a policy turns them off.

```typescript theme={"system"}
await cline.start({
  prompt: "Review this change",
  config: { /* ...model/runtime config */ },
  plugins: {
    "*": { enabled: false },
    "code-review": { enabled: true },
  },
})
```

A session only gets tools, hooks, rules, and providers from plugins it enabled. Plugin tools still go through toolPolicies. The policy applies in worker mode; the opt-in sandbox mode loads every discovered plugin.
