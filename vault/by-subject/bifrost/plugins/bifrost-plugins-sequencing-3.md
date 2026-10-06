---
title: "Plugin Sequencing: When to use each placement"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/sequencing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugin Sequencing: When to use each placement."
relates_to: ["bifrost-plugins-sequencing", "bifrost-plugins-sequencing-2"]
---

# Plugin Sequencing

> Source: https://docs.getbifrost.ai/plugins/sequencing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugin Sequencing: When to use each placement.

## When to use each placement

### `pre_builtin` - run before built-in plugins

Use this when your plugin needs to:

* **Validate or authenticate** requests before any built-in processing
* **Enrich requests** with data that built-in plugins should see (e.g., injecting headers or metadata)
* **Short-circuit** requests before they reach governance checks or telemetry

### `post_builtin` (default) - run after built-in plugins

Use this when your plugin needs to:

* **Transform responses** after all built-in processing is complete
* **Log or analyze** the final request/response (after governance, telemetry, etc.)
* **Add custom headers** or modify the response before it reaches the client

<Tip>
  When in doubt, use the default `post_builtin` placement. Most custom plugins - logging, analytics, response transformations - work best after built-in plugins have finished their processing.
</Tip>

***

## Next steps

* **[Writing a Go plugin](./writing-go-plugin)** - Build your first custom plugin with `PreRequestHook`, `PreLLMHook`, and `PostLLMHook`
* **[Writing a WASM plugin](./writing-wasm-plugin)** - Build a portable WASM plugin
* **[Plugin architecture](../architecture/core/plugins)** - Deep dive into the plugin lifecycle and hook execution model

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
