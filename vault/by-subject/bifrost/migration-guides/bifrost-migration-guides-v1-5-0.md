---
title: "Migrating to v1.5.0"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v1.5.0."
relates_to: ["bifrost-migration-guides-v1-5-0-2"]
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v1.5.0.

> Breaking changes and migration instructions for the v1.5.0 release

v1.5.0 introduces several breaking changes across provider key configuration, Virtual Key semantics, the Go SDK, and the REST API. This page consolidates every breaking change with before/after examples and a migration checklist.

<Warning>
  **Make a database backup before upgrading.** Automatic database migrations run on startup and are not revertible. A backup is the only way to restore a previous state if anything goes wrong. A database successfully migrated to v1.5.0 cannot be used to run v1.4.x.
</Warning>

***

## Automatic Database Migration

If you are running Bifrost with a database (SQLite or Postgres), existing data is automatically migrated on startup. You do not need to manually update your database records.

The following automatic migrations run on upgrade:

* Provider keys with `models: []` are converted to `models: ["*"]`
* Virtual Key provider configs with `allowed_models: []` are converted to `allowed_models: ["*"]`
* Virtual Keys with no `provider_configs` are backfilled with all currently configured providers (`allowed_models: ["*"]`, `key_ids: ["*"]`)
* Virtual Keys with no `mcp_configs` are backfilled with all currently connected MCP clients (`tools_to_execute: ["*"]`)
* Per-provider `deployments` maps (Azure, Bedrock, Vertex, Replicate) are migrated into the unified `aliases` field

**The automatic migration only protects your existing data.** Any new configuration created after upgrading - via `config.json` or the REST API - must follow the new semantics described below.

***

## Breaking Change 1: Empty Array Now Means "Deny All"

v1.5.0 flips the meaning of empty arrays across all allow-list fields:

| What you write | v1.4.x meaning | v1.5.0 meaning |
| - | - | - |
| `[]` (empty array) | Allow **all** | Allow **none** |
| `["*"]` (wildcard) | Not applicable | Allow **all** |
| `["a", "b"]` | Only `a` and `b` | Only `a` and `b` (unchanged) |

This affects four fields:

| Field | Where |
| - | - |
| `models` | Provider key |
| `allowed_models` | Virtual Key provider config |
| `key_ids` | Virtual Key provider config |
| `tools_to_execute` | Virtual Key MCP config |

### Provider key `models`

**Before:**

```json theme={null}
{ "value": "env.OPENAI_API_KEY", "models": [] }
```

`models: []` → key served all models

**After:**

```json theme={null}
{ "value": "env.OPENAI_API_KEY", "models": ["*"] }
```

### Virtual Key `allowed_models`

**Before:**

```json theme={null}
{ "provider": "openai", "weight": 1.0 }
```

Missing `allowed_models` → all models allowed

**After:**

```json theme={null}
{ "provider": "openai", "allowed_models": ["*"], "key_ids": ["*"], "weight": 1.0 }
```

### Virtual Key MCP `tools_to_execute`

**Before:**

```json theme={null}
{ "mcp_client_name": "my-tools", "tools_to_execute": [] }
```

**After:**

```json theme={null}
{ "mcp_client_name": "my-tools", "tools_to_execute": ["*"] }
```

***

## Breaking Change 2: `allowed_keys` Renamed to `key_ids`

The field used to restrict which provider API keys a Virtual Key can use has been renamed from `allowed_keys` to `key_ids`. The deny-by-default rule also applies - omitting the field or setting it to `[]` now blocks all keys.

<Note>
  Unlike `allowed_models`, there is no automatic database migration for `key_ids`. An empty or omitted `key_ids` disables all key selection. You must explicitly use `["*"]` to restore allow-all behavior.
</Note>

**Before:**

```json theme={null}
{ "provider": "openai", "allowed_keys": ["key-prod-001"], "weight": 1.0 }
```

**After:**

```json theme={null}
{ "provider": "openai", "key_ids": ["key-prod-001"], "allowed_models": ["*"], "weight": 1.0 }
```

To allow all keys:

```json theme={null}
{ "provider": "openai", "key_ids": ["*"], "allowed_models": ["*"], "weight": 1.0 }
```

***
