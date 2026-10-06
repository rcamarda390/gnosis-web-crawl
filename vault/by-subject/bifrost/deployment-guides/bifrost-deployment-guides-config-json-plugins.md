---
title: "Plugins"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins."
relates_to: ["bifrost-deployment-guides-config-json-plugins-2"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins.

> Configure Bifrost plugins in config.json - semantic cache, OpenTelemetry, Maxim, Datadog, and custom plugins

<Note>
  **The `plugins` array only controls explicitly opt-in plugins**: `semantic_cache`, `otel`, `maxim`, `datadog` (enterprise), and custom plugins.

  **Telemetry, logging, and governance are auto-loaded built-ins** - they are always active and configured via the `client` block and dedicated top-level keys, not the `plugins` array.
</Note>

<Note>
  In DB-backed deployments, plugin sync depends on the reconciliation mode. Split mode preserves DB plugins, including UI edits, unless the plugin's entry in `config.json` changed since the last sync — detected by comparing a stored hash of that entry, so any field change syncs. With `source_of_truth: "config.json"`, a present `plugins` array is authoritative; `plugins: []` removes stored opt-in plugins. See [Source of Truth & Reconciliation](/deployment-guides/config-json/source-of-truth).
</Note>

***

## Auto-Loaded Built-ins

These plugins start automatically. You do **not** add them to the `plugins` array.

| Plugin | Always active? | How to configure |
| - | - | - |
| **Telemetry** (Prometheus `/metrics`) | Yes, always | `client.prometheus_labels` for custom labels; push gateway via `plugins` entry once DB-backed mode is running |
| **Logging** | When `client.enable_logging: true` and `logs_store` is configured | `client.enable_logging`, `client.disable_content_logging`, `client.logging_headers` |
| **Governance** | Yes, always (OSS) | `client.enforce_auth_on_inference` for VK enforcement; `governance.*` for virtual keys / budgets / routing rules |

See [Client Configuration](/deployment-guides/config-json/client) and [Governance](/deployment-guides/config-json/governance) for full details.

***

## Plugin Array Structure

Every entry in the `plugins` array supports these common fields:

| Field | Type | Required | Description |
| - | - | - | - |
| `name` | string | Yes | Plugin name |
| `enabled` | boolean | Yes | Enable or disable this plugin |
| `config` | object | Varies | Plugin-specific configuration |
| `path` | string | No | Path to a custom plugin binary or WASM file |
| `placement` | string | No | 🛑 **DB-Backed Only.** Execution metadata (`"pre_builtin"`, `"builtin"`, `"post_builtin"`) persisted on `TablePlugin` and used for ordering behavior. Setting or changing it reloads the plugin entry from `config.json`; omit it and the stored value is kept. |
| `order` | integer | No | 🛑 **DB-Backed Only.** Execution metadata persisted on `TablePlugin`; within a placement group, lower values run earlier. Follows the same rule as `placement`: setting or changing it reloads the entry, omitting it keeps the stored value. |

<Note>
  `name`, `enabled`, `path`, and `config` are the core plugin config fields. In DB-backed mode, `placement` and `order` are persisted on `TablePlugin` and used during sync/runtime ordering.
</Note>

***

<Tabs>
  <Tab title="Semantic Cache">
    ### Semantic Cache

    Caches LLM responses by semantic similarity. Returns a cached response when an incoming request is semantically close enough to a previous one.

    Requires a [vector store](/deployment-guides/config-json/storage#vector_store) to be configured.
