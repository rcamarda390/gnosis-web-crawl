---
title: "Clustering: Node Identity and Region"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Node Identity and Region."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-3.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Node Identity and Region.

## Node Identity and Region

Each node in the cluster has two pieces of identity metadata:

* node_id - configured via cluster_config.node_id and surfaced in cluster status output, the React Flow topology view, and diagnostics. The actual memberlist node name is derived from this value combined with the gossip port. If you omit node_id, set one explicitly per pod or instance to make cluster status readable; UUID-style IDs are fine.
* region - free-form region label (e.g. "us-east-1", "eu-west") read from cluster_config.region and propagated in node metadata. Defaults to "unknown" when omitted. Region is used for regional leader election and for region-aware operations; it does not gate gossip scope or membership.

## Leader Election

Bifrost runs two leader elections in parallel: one cluster-wide and one per region.

| Election | Scope | What it does |
| - | - | - |
| Cluster leader | All StateAlive nodes in the cluster | Coordinates cluster-wide singleton tasks (e.g. pricing URL fetch and broadcast) so only one node hits the upstream and other nodes receive the result via gRPC |
| Regional leader | Nodes within the same region value | Coordinates region-scoped operations |

Election is deterministic: the lexicographically-first healthy member wins. The election loop re-evaluates membership every 30 seconds, so leadership transfers automatically when nodes join, leave, or fail. There is nothing to configure - leader election runs whenever clustering is enabled.

## Minimum Node Requirements

> [!NOTE]
>
> Recommended: 3+ nodes minimum for optimal fault tolerance.

| Cluster Size | Fault Tolerance | Use Case |
| - | - | - |
| 3 nodes | 1 node failure | Small production deployments |
| 5 nodes | 2 node failures | Medium production deployments |
| 7+ nodes | 3+ node failures | Large enterprise deployments |

## Core Configuration Structure

The new clustering configuration uses a cluster_config object with integrated service discovery:

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "node_id": "bifrost-1",
    "region": "us-east-1",
    "discovery": {
      "enabled": true,
      "type": "kubernetes",
      "service_name": "bifrost-cluster"
    },
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    },
    "grpc": {
      "port": 10102,
      "dial_timeout_seconds": 5
    }
  }
}
```

> [!NOTE]
>
> Required ports for v1.4.x and later:
>
> * 10101/TCP and 10101/UDP for memberlist gossip (membership and liveness)
> * 10102/TCP for the gRPC counter sync transport (application messages)
>
> Both ports must be reachable peer-to-peer between cluster nodes. NetworkPolicies, security groups, and firewall rules need to allow traffic on both.

Discovery-specific fields (e.g. k8s_label_selector, consul_address, etcd_endpoints) slot into the discovery object alongside type - see each method's section below.

> [!NOTE]
>
> At startup, cluster mode requires either a non-empty peers list or discovery.enabled: true.

## Common Discovery Configuration Fields

All discovery methods support these common fields:

| Field | Type | Required | Description |
| - | - | - | - |
| enabled | boolean | No | Enable/disable discovery (must be true to use discovery at runtime) |
| type | string | Yes | Discovery type: kubernetes, consul, etcd, dns, udp, mdns |
| service_name | string | Conditional | Required for consul, etcd, udp, and typically mdns; optional for kubernetes and dns |
| bind_port | integer | No | Port for cluster communication (default: 10101) |
| dial_timeout | duration | No | Discovery timeout (default: 10s) |
| allowed_address_space | array | No | CIDR ranges to filter discovered nodes (e.g., ["10.0.0.0/8"]) |

## Gossip Configuration

| Field | Description | Default |
| - | - | - |
| port | Memberlist gossip port (used for both TCP and UDP) | 10101 |
| timeout_seconds | Health check timeout | 10 |
| success_threshold | Successful checks to mark healthy | 3 |
| failure_threshold | Failed checks to mark unhealthy | 3 |
