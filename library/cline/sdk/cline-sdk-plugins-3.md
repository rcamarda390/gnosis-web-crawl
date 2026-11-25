---
title: "Plugins Overview: Setup and Call Context"
category: sdk
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/sdk/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins Overview: Setup and Call Context."
relates_to:
  - by-subject/cline/sdk/cline-sdk-plugins.md
  - by-subject/cline/sdk/cline-sdk-plugins-2.md
  - by-subject/cline/sdk/cline-sdk-plugins-4.md
---

# Plugins Overview

> Source: https://docs.cline.bot/sdk/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins Overview: Setup and Call Context.

## Setup and Call Context

setup(api, ctx) receives the session's context:

| Field | Meaning |
| - | - |
| ctx.cwd | The session's working directory |
| ctx.session?.sessionId | The session that is setting the plugin up |
| ctx.emitEvent(name, payload) | Sends a plugin event, such as steer_message, to that session |
| ctx.workspaceInfo | Workspace root and git metadata |
| ctx.onDispose(fn) | Registers cleanup to run when that session ends |

When a session ends, the host runs your onDispose callbacks. Plugins share the host process, so stop everything you start for a session there: timers, child processes, sockets, listeners on shared emitters.

```typescript theme={"system"}
setup(api, ctx) {
  const child = spawn("my-watcher", { cwd: ctx.cwd })
  const timer = setInterval(poll, 5_000)
  ctx.onDispose?.(() => { child.kill(); clearInterval(timer) })
}
```

Plugin tools also receive cwd and emitEvent in their call context (execute(input, context)). globalThis.__clinePluginHost.emitEvent still works for plugins written for the sandbox; it routes to the session whose hook or tool is running.

## Plugin Status and Errors

The host wraps every plugin call and records what goes wrong, so a broken plugin never just loses its tools silently.

| Call | Timeout | On failure |
| - | - | - |
| Import | 4 s (CLINE_PLUGIN_IMPORT_TIMEOUT_MS) | Plugin is failed |
| setup() | 4 s | That session loses the plugin (none of its registrations are kept) and the status shows failed; other sessions keep working, and the next session tries again |
| Hook | 3 s | Plugin is degraded; the run continues unless hookErrorMode is "throw" |
| Tool | 60 s, or the tool's timeoutMs | The error goes back to the model as a tool error; plugin is degraded |
| Command, rule content, message builder | 60 s | A command throws to its caller; a rule contributes no text; a message builder leaves messages unchanged; plugin is degraded |

Five failures in a row turn a degraded plugin failed. An import failure, or five failed calls in a row, turns the plugin off for every session using it until it is reloaded or its source changes. A successful reload does not interrupt running sessions: they keep the copy they started with, and new sessions get the new code. A reload whose import fails turns the plugin off for running sessions too, and they are told why. In the hub, a stray exception or unhandled rejection whose stack points into a plugin marks that plugin failed instead of stopping the hub.

Each plugin has a status of loading, ready, degraded, failed, or disabled. Its last error records the phase (discover, import, setup, hook:<name>, tool:<name>, command:<name>, or uncaught), the message, the stack, the plugin path, and a timestamp. The status also counts errors and timeouts.

To read status:

## Plugin Status and Errors (cont. 1)

* StartSessionResult.pluginIssues lists the plugins the session asked for but doesn't have.
* Plugins that fail later in the session (setup() and hooks run on the first turn) are reported to that session as a status notice event, with the issue in metadata.pluginIssue.
* Hub clients can send plugins.status (or plugins.list) for every plugin's status, last error, and the sessions using it. plugins.reload with { plugin: "<name or path>" } re-imports one plugin without restarting the hub. The hub broadcasts a plugin.status_changed event when a status changes.

## Installing Plugins via CLI

Plugins can also be installed from file URLs, npm, git, or local paths using cline plugin install. See [Plugins](by-subject/cline/customization/cline-customization-plugins.md) for install commands, the manifest format, and directory layout.
