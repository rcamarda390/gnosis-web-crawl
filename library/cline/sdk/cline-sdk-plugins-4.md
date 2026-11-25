---
title: "Plugins Overview: Hooks"
category: sdk
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/sdk/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Plugins Overview: Hooks."
relates_to:
  - by-subject/cline/sdk/cline-sdk-plugins.md
  - by-subject/cline/sdk/cline-sdk-plugins-3.md
---

# Plugins Overview

> Source: https://docs.cline.bot/sdk/plugins.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins Overview: Hooks.

## Hooks

Plugin hooks are functions in the plugin's hooks object. Each one receives a context with the current runtime snapshot (agent id, conversation id, iteration, messages, usage), and some can return a result that changes what happens next.

| Hook | When it runs | It can return |
| - | - | - |
| beforeRun | Before a run starts | stop and reason to end the run; appendContext to add text the model sees on its first request |
| afterRun | After a run ends, with its result | Nothing; use it for metrics, notifications, cleanup |
| beforeModel | Before each model request, with the request | messages, tools, or options to change the request; stop and reason to end the run |
| afterModel | After each model response, with the assistantMessage and finishReason | stop and reason |
| beforeTool | Before a tool runs, with the tool, toolCall, and input | skip and reason to block the call (the reason goes back to the model); input to replace the input; policy (for example { autoApprove: false }) to require approval; appendContext; stop |
| afterTool | After a tool runs, with the result and timing | result to replace the result; appendContext; stop and reason |
| onEvent | For runtime events | Nothing |

To block dangerous tool calls, return { skip: true, reason } from beforeTool, or require approval with { policy: { autoApprove: false } }.

### When a hook fails

Each plugin hook call has a 3-second timeout. If a hook throws, rejects, or times out, the session's hookErrorMode decides what happens:

| hookErrorMode | Effect |
| - | - |
| "ignore" (default) | The failure is recorded and reported, and the run continues as if the hook returned nothing |
| "throw" | The error is rethrown and the run fails |

A hook that keeps failing marks its plugin degraded, then failed after five failures in a row. See Plugin Status and Errors.

## Build a Plugin

For a step-by-step plugin tutorial, see [Writing Plugins](https://docs.cline.bot/sdk/guides/writing-plugins.md).

## SDK Examples

The [SDK repository](https://github.com/cline/cline/tree/main/sdk) includes ready-to-run plugin examples under [examples/plugins/](https://github.com/cline/cline/tree/main/sdk/examples/plugins), including tool registration, lifecycle metrics, notifications, custom compaction, policy guards, web search, background jobs, TypeScript LSP tools, and multi-agent teams.

See [Plugin Examples](https://docs.cline.bot/sdk/plugin-examples.md) for the full list and usage commands.
