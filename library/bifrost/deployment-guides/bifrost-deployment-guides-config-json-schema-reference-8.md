---
title: "Schema Reference: governance.business_units"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: governance.business_units."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-9.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: governance.business_units.

## governance.business_units

Enterprise-only. Declares business unit definitions and their governance.

```json theme={null}
{
  "governance": {
    "business_units": [
      {
        "id": "bu-platform",
        "name": "Platform",
        "access_profile": "Engineering Baseline"
      }
    ]
  }
}
```

| Field | Type | Description |
| - | - | - |
| id | string | Stable identifier, referenced by other config rows. |
| name | string | Display name. |
| access_profile | string | Name of the [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) the business unit holds. Teams and customers take the same field. See [Access profiles on teams, customers, and business units](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md). |

This section defines business units, not who belongs to them. Members are users, and they are added by an admin or by your identity provider — not from config.json, which cannot reference users that do not exist yet at startup. See [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md).

## cluster_config

Enterprise-only clustering settings for multi-node deployments.

| Sub-key | Description |
| - | - |
| enabled | Enables cluster mode |
| region | Region label used by enterprise clustering |
| peers | Static peer list (host:port) |
| gossip | Gossip/memberlist port + liveness thresholds |
| discovery | Auto-discovery configuration (kubernetes, dns, udp, consul, etcd, mdns) |

Full documentation: [Cluster](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md).

## load_balancer_config

Enterprise-only. Supports direction_selection_enabled, route_selection_enabled, append_fallbacks_to_pinned, reroute_failed_directions, reroute_target, prune_failed_fallbacks, history_enabled, history_retention_days, and snapshot_persist_interval_seconds. Only the keys you list are applied; settings saved from the dashboard or API take precedence.

Full documentation: [Adaptive Routing settings](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md).

## circuit_breaker_config

Enterprise-only. One sub-key: policies (array). A policy is inactive unless enabled is true.

Full documentation: [Circuit Breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md).

## config_store, logs_store, vector_store

Storage backends. Each has enabled (boolean), type (string), and config (object).

| Store | Types |
| - | - |
| config_store | "sqlite", "postgres" |
| logs_store | "sqlite", "postgres", "clickhouse" (+ optional object_storage for LLM and MCP logs) |
| vector_store | "weaviate", "redis", "qdrant", "pinecone", "pgvector", "chromem" ("redis" also covers Valkey-compatible endpoints) |

Full documentation: [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md).
