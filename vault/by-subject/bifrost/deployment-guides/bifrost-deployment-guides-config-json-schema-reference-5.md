---
title: "Schema Reference: `governance.roles` (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Schema Reference: `governance.roles` (cont. 1)."
relates_to: ["bifrost-deployment-guides-config-json-schema-reference", "bifrost-deployment-guides-config-json-schema-reference-4", "bifrost-deployment-guides-config-json-schema-reference-6"]
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Schema Reference: `governance.roles` (cont. 1).

## `governance.roles` (cont. 1)

Resource and operation names must match Bifrost's own spelling exactly. Resources are PascalCase - `VirtualKeys`, `PromptRepository`, `Teams`, `Customers`, `BusinessUnits`, `AccessProfiles`, `Users`, `RBAC`, `APIKeys`, `Logs`, `AuditLogs`, `MCPGateway`, `RoutingRules`, `GuardrailsConfig`, and so on. Operations are normally `Create`, `View`, `Update`, and `Delete`; a few resources add their own, such as `Reveal` on `Logs`, `Download` on `AuditLogs`, and `CreateStandalone` on `VirtualKeys`.

<Warning>
  A permission Bifrost does not recognise is skipped with a warning in the startup logs, not
  rejected. A misspelling like `virtual_keys` or `read` leaves the role without that permission
  instead of failing the sync, so check the logs after editing this section.
</Warning>

The `access_profiles` list is the full set of profiles the role grants. On each sync Bifrost attaches any that are missing and removes any that are no longer listed, so editing the list is how you change what a role grants. Note that an explicit empty list (`"access_profiles": []`) means "grant nothing" and removes every profile from the role — leaving the field out entirely is different, and falls back to the deprecated `access_profile`.

<Note>
  Switching a role from `access_profile: "X"` to `access_profiles: ["X"]` is a no-op — Bifrost treats
  the two as the same declaration, so nothing re-syncs on upgrade.
</Note>

***

## `governance.business_units`

Enterprise-only. Declares business unit **definitions** and their governance.

```json theme={null}
{
  "governance": {
    "business_units": [
      {
        "id": "bu-platform",
        "name": "Platform"
      }
    ]
  }
}
```

| Field | Type | Description |
| - | - | - |
| `id` | string | Stable identifier, referenced by other config rows. |
| `name` | string | Display name. |

This section defines business units, not who belongs to them. Members are users, and they are added by an admin or by your identity provider — not from `config.json`, which cannot reference users that do not exist yet at startup. See [User Provisioning](/enterprise/user-provisioning#business-unit-membership).

***

## `cluster_config`

Enterprise-only clustering settings for multi-node deployments.

| Sub-key | Description |
| - | - |
| `enabled` | Enables cluster mode |
| `region` | Region label used by enterprise clustering |
| `peers` | Static peer list (`host:port`) |
| `gossip` | Gossip/memberlist port + liveness thresholds |
| `discovery` | Auto-discovery configuration (`kubernetes`, `dns`, `udp`, `consul`, `etcd`, `mdns`) |

Full documentation: [Cluster](/deployment-guides/config-json/cluster).

***

## `config_store`, `logs_store`, `vector_store`

Storage backends. Each has `enabled` (boolean), `type` (string), and `config` (object).

| Store | Types |
| - | - |
| `config_store` | `"sqlite"`, `"postgres"` |
| `logs_store` | `"sqlite"`, `"postgres"`, `"clickhouse"` (+ optional `object_storage` for LLM and MCP logs) |
| `vector_store` | `"weaviate"`, `"redis"`, `"qdrant"`, `"pinecone"` (`"redis"` also covers Valkey-compatible endpoints) |

Full documentation: [Storage](/deployment-guides/config-json/storage).

***
