---
title: "Clustering: Mixed-Version Rollouts"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Mixed-Version Rollouts."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-15.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-17.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Mixed-Version Rollouts.

## Mixed-Version Rollouts

Bifrost negotiates per-peer capabilities so newer and older cluster members can run side-by-side during rolling upgrades. Peers advertise the ack:v1 capability in their gossip metadata; a node only tracks ACKs from peers that advertise it. Older peers still receive broadcasts but are excluded from the pending-ACK set so they don't trigger false "unacked" metrics or unnecessary retries.

In practice this means: you can roll out a new Bifrost version one pod at a time, and the cluster will degrade ACK tracking gracefully for the older pods until they're replaced. Rolling-update strategies (Kubernetes RollingUpdate, Nomad canaries, etc.) are supported without quorum loss.

## Leader-Coordinated Tasks

A small number of cluster-wide tasks run only on the elected leader, with results broadcast over gRPC so followers stay in sync without each one independently doing the work. The clearest example is pricing sync: only the leader fetches the upstream pricing URL on the configured interval and then broadcasts a database reload message; followers reload from the local store rather than each making the upstream HTTP call. Adaptive routing state follows the same pattern: each regional leader writes its region's key health, and the cluster leader writes the cluster's [held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md), to the config store every Save Routing State Every interval (5 minutes by default), so a node that starts while no other node is running restores them instead of relearning every refused key.

There is no configuration to enable this - leader-coordinated tasks engage automatically when clustering is enabled. If the leader fails, the next election (within \~30 seconds) hands the responsibility to a new node.

## Replicated Entity Types

Every replicated message carries an EntityType identifying the kind of state being broadcast. The cluster replicates the following entity types over gRPC:

| Category | Entity Types |
| - | - |
| Catalog & Providers | model_catalog, provider, model_config, pricing, pricing_override |
| Governance | governance, virtual_key, team, customer, business_unit_governance, user_governance, access_profile, api_key |
| Security & Auth | auth_config, rbac, proxy_config, client_config |
| Routing & Load Balancing | routing_rule, load_balancing, load_balancing_log |
| MCP | mcp_tool, virtual_mcp (legacy: mcp_tool_group) |
| Guardrails | guardrail, guardrail_config, guardrail_sampling |
| Plugins & Connectors | plugin, observability_connector |
| Prompts & Storage | prompt_deployment, kv_store |
| Cluster | cluster_diagnostic (no-op probe used by the diagnostic flow) |

Each entity type follows the same broadcast and dedup rules: a unique message ID, a SentAt timestamp, and a deduper TTL on the receiver side. Newer messages with the same ID invalidate older ones, so a late-arriving stale message will not overwrite fresh state.
