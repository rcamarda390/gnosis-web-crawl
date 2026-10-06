---
title: "Multinode Deployment"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Multinode Deployment."
relates_to: ["bifrost-deployment-guides-how-to-multinode-2"]
---

# Multinode Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Multinode Deployment.

> Deploy multiple Bifrost nodes with shared configuration for high availability in OSS deployments

## Overview

Running multiple Bifrost nodes provides high availability, load distribution, and fault tolerance for your AI gateway. This guide covers the recommended approach for deploying multiple Bifrost nodes in OSS deployments.

<Warning>
  Running multiple OSS Bifrost nodes with a Postgres backend is not supported.

  Here is the short technical explanation:

  * Bifrost is designed to keep all critical information in memory, including provider configs, API keys, budgets, usage, and traffic distribution.
  * Once a node is initialized, it does not read this information back from the database.
  * In the Enterprise version, we use a slightly modified version of RAFT to synchronize this state in real time across nodes, while the database acts only as a dumb store.
  * Based on our current view, OSS is sufficient for startups and medium-scale teams, and can easily handle around 3,000–5,000 RPS on a single instance.
  * If you need high availability and enterprise capabilities such as real-time synchronization, the Enterprise plan is the right fit.
  * And yes, that is part of how we draw the OSS vs Enterprise line 💰.
</Warning>

### OSS vs Enterprise

| Aspect | OSS Approach | Enterprise Approach |
| - | - | - |
| **Configuration Source** | Shared `config.json` file | Database with P2P sync |
| **Sync Mechanism** | File sharing (ConfigMap, volumes) | Gossip protocol (real-time) |
| **Config Updates** | Modify file + restart nodes | UI/API with automatic propagation |

***

## How It Works

All configuration in Bifrost is loaded into memory at startup. For OSS multinode deployments, the recommended approach is to use `config.json` **without** `config_store` enabled.

### `config.json` as Single Source of Truth

When you deploy without `config_store`:

* **No database involved** - `config.json` is the only configuration source
* **Shared file** - All nodes read from the same `config.json` file
* **Identical configuration** - Since the source is shared, all nodes automatically have the same configuration
* **No sync needed** - The shared file itself ensures consistency

<Frame>
  <img src="https://mintcdn.com/bifrost/Y0t6PENmoYOoYyEe/media/oss-multinode.png?fit=max&auto=format&n=Y0t6PENmoYOoYyEe&q=85&s=854f9485b56deae872055d54f50791c9" alt="OSS multi-node setup" width="1718" height="1004" data-path="media/oss-multinode.png" />
</Frame>

***

## Why not to use `config_store` for Multinode OSS?

Using `config_store` (database-backed configuration) with multiple nodes in OSS creates a **synchronization problem**:

1. **Config changes are local** - When you update configuration via the UI or API, it updates the database and the in-memory config on that specific node only
2. **No propagation mechanism** - Other nodes don't know about the change; they keep their existing in-memory configuration
3. **Nodes become out of sync** - Different nodes end up with different configurations
4. **Restart required** - You'd have to restart all nodes after every config change to bring them back in sync

This defeats the purpose of having database-backed configuration with real-time updates.

<Warning>
  Without P2P clustering (Enterprise feature), there's no mechanism to notify other nodes of configuration changes. For OSS multinode deployments, use the shared `config.json` approach instead.
</Warning>

### Enterprise Solution

Bifrost Enterprise includes **P2P clustering** with gossip protocol that automatically syncs configuration changes across all nodes in real-time. See the [Clustering documentation](/enterprise/clustering) for details.

***
