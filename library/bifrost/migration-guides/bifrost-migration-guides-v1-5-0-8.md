---
title: "Migrating to v1.5.0: Breaking Change 16: Semantic Cache cleanup_on_shutdown Removed"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Breaking Change 16: Semantic Cache cleanup_on_shutdown Removed."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-7.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-9.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Breaking Change 16: Semantic Cache cleanup_on_shutdown Removed.

## Breaking Change 16: Semantic Cache cleanup_on_shutdown Removed

The cleanup_on_shutdown option on the semantic cache plugin config has been removed. Cache entries and the vector store namespace are no longer deleted when Bifrost shuts down — cache data always persists between restarts.

Before:

```json theme={null}
{
  "plugins": {
    "semantic_cache": {
      "config": {
        "ttl": "5m",
        "cleanup_on_shutdown": true
      }
    }
  }
}
```

After:

```json theme={null}
{
  "plugins": {
    "semantic_cache": {
      "config": {
        "ttl": "5m"
      }
    }
  }
}
```

The field is no longer part of the config schema and will be rejected by validation. Remove it from config.json, Helm values, and any PUT /api/config payloads.

### How to clear cache data

If you previously relied on cleanup_on_shutdown: true to drop the cache on restart, use one of the supported invalidation paths instead:

* DELETE /api/cache/clear/{cacheId} — invalidate a single entry
* DELETE /api/cache/clear-by-key/{cacheKey} — invalidate all entries for a cache key
* Drop the vector store class/collection or point vector_store_namespace at a fresh name to start clean

### Dimension / provider / model changes

The previous cleanup_on_shutdown: true + restart workflow was the documented escape hatch for changing dimension (or switching to an embedding provider/model that produces a different vector size). That option is gone. To rotate the namespace now, either:

* point vector_store_namespace at a fresh name, or
* drop the existing class/index in your vector store before restarting

## Opting Out: version: 1 Compatibility Mode

If you are not ready to adopt the new deny-by-default semantics, you can add a single field to config.json to restore v1.4.x behavior for all allow-list fields loaded from that file:

```json theme={null}
{
  "version": 1,
  "providers": { ... }
}
```

| Value | Behavior |
| - | - |
| 2 (default, omitted) | v1.5.0 semantics - empty = deny all, ["*"] = allow all |
| 1 | v1.4.x semantics - empty = allow all |

What version: 1 normalizes at startup (before any other processing):

| Field | Without version: 1 | With version: 1 |
| - | - | - |
| Provider key models: [] | Deny all models | Allow all models (→ ["*"]) |
| VK provider_configs: [] | No providers allowed | All configured providers added with allowed_models: ["*"] |
| VK provider config allowed_models: [] | Deny all models | Allow all models (→ ["*"]) |
| VK provider config key_ids: [] | No keys allowed | All keys allowed (→ key_ids: ["*"]) |
| VK mcp_configs: [] | No MCP tools allowed | All configured MCP clients added with tools_to_execute: ["*"] |

> [!NOTE]
>
> version: 1 only applies to configuration loaded from config.json. Virtual Keys created or updated via the REST API always use v1.5.0 semantics regardless of this setting. The automatic database migration that runs on startup is also unaffected.

> [!WARNING]
>
> version: 1 is a temporary compatibility shim. Plan to migrate your config.json to explicit ["*"] wildcards and remove the version field before the next major release.
