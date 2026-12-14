---
title: "Schema Reference: Top-Level Keys (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: Top-Level Keys (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-3.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: Top-Level Keys (cont. 1).

## Top-Level Keys (cont. 1)

| Key | Type | Description | Guide |
| - | - | - | - |
| access_profiles | array | Access profile templates for enterprise RBAC/governance controls *(enterprise only)* | [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) |
| cluster_config | object | Cluster mode settings: gossip, peers, and auto-discovery backends *(enterprise only)* | [Cluster](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md) |
| load_balancer_config | object | Adaptive routing settings: provider and key selection, redirects, fallback pruning, routing history *(enterprise only)* | [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md) |
| circuit_breaker_config | object | Circuit breaker policies that move traffic from a primary provider and model to a fallback *(enterprise only)* | [Circuit Breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md) |
| config_store | object | Configuration database backend - SQLite, PostgreSQL, or disabled (file-only mode) | [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) |
| logs_store | object | Request/response log database - SQLite, PostgreSQL, ClickHouse + optional S3/GCS offload | [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) |
| vector_store | object | Vector database for semantic cache - Weaviate, Redis, Valkey, Qdrant, Pinecone, pgvector, Chromem | [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) |
| plugins | array | Opt-in plugins: semantic_cache, otel, maxim, datadog, custom | [Plugins](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md) |
| framework | object | Model pricing catalog URL and sync interval | Framework |

## Top-Level Keys (cont. 2)

| Key | Type | Description | Guide |
| - | - | - | - |
| datasheet_overrides | array | Edits to the synced model datasheet (limits, capabilities, base prices) and custom models, re-applied after every sync | [Datasheet Editor](by-subject/bifrost/providers/bifrost-providers-datasheet-editor.md) |
| mcp | object | MCP server and tool configuration | MCP |
| websocket | object | WebSocket / Realtime API connection pool tuning | WebSocket |
| server | object | HTTP server settings read at startup: header buffer size, URL path prefix, body buffer pooling, plugin download allowlist, Agent Gateway gRPC | Server |
| proxy_config | object | Global outbound proxy and which components use it (SCIM directory sync, inference, API) | [Client](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) |
| warp | object | Warp settings: models, behaviour and limits, log search, and topics | [Warp](by-subject/bifrost/features/bifrost-features-warp.md) |
| auth_config | object | Deprecated - use governance.auth_config | [Client](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) |

## version

Controls how empty arrays in the allow-list fields of provider keys (models) and virtual keys (allowed_models, key_ids, tools_to_execute) are interpreted:

| Value | Behaviour |
| - | - |
| 2 *(default, v1.5.0+)* | Empty array = deny all; ["*"] = allow all |
| 1 *(v1.4.x compat)* | Empty array = allow all |

Omitting version uses v2 semantics. Set "version": 1 only if you are migrating from v1.4.x and need the old behaviour temporarily.

Projects declared under governance.projects are not covered by this switch: their key_ids and tools_to_execute always treat an empty or omitted array as granting nothing, under either value.
