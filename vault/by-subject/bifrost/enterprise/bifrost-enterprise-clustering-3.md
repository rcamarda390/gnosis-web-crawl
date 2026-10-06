---
title: "Clustering: Core Configuration Structure"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Core Configuration Structure."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-2", "bifrost-enterprise-clustering-4"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Core Configuration Structure.

## Core Configuration Structure

The new clustering configuration uses a `cluster_config` object with integrated service discovery:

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

<Note>
  **Required ports for v1.4.x and later:**

  * `10101/TCP` and `10101/UDP` for memberlist gossip (membership and liveness)
  * `10102/TCP` for the gRPC counter sync transport (application messages)

  Both ports must be reachable peer-to-peer between cluster nodes. NetworkPolicies, security groups, and firewall rules need to allow traffic on both.
</Note>

Discovery-specific fields (e.g. `k8s_label_selector`, `consul_address`, `etcd_endpoints`) slot into the `discovery` object alongside `type` - see each method's section below.

<Note>
  At startup, cluster mode requires either a non-empty `peers` list or `discovery.enabled: true`.
</Note>

## Common Discovery Configuration Fields

All discovery methods support these common fields:

| Field | Type | Required | Description |
| - | - | - | - |
| `enabled` | boolean | No | Enable/disable discovery (must be `true` to use discovery at runtime) |
| `type` | string | Yes | Discovery type: `kubernetes`, `consul`, `etcd`, `dns`, `udp`, `mdns` |
| `service_name` | string | Conditional | Required for `consul`, `etcd`, `udp`, and typically `mdns`; optional for `kubernetes` and `dns` |
| `bind_port` | integer | No | Port for cluster communication (default: 10101) |
| `dial_timeout` | duration | No | Discovery timeout (default: 10s) |
| `allowed_address_space` | array | No | CIDR ranges to filter discovered nodes (e.g., `["10.0.0.0/8"]`) |

## Gossip Configuration

| Field | Description | Default |
| - | - | - |
| `port` | Memberlist gossip port (used for both TCP and UDP) | 10101 |
| `timeout_seconds` | Health check timeout | 10 |
| `success_threshold` | Successful checks to mark healthy | 3 |
| `failure_threshold` | Failed checks to mark unhealthy | 3 |

## gRPC Configuration

The gRPC transport carries all application messages and counter sync between nodes. It is enabled automatically whenever `cluster_config.enabled` is `true`; configuration is optional.

| Field | Description | Default |
| - | - | - |
| `port` | TCP port for the cluster gRPC server | 10102 |
| `dial_timeout_seconds` | Timeout when dialing a peer for gRPC | 5 |

If you omit the `grpc` block entirely, both defaults apply. Override only when the defaults conflict with your environment (e.g. another service already binding `10102`).

## Top-level Fields

| Field | Type | Required | Description |
| - | - | - | - |
| `enabled` | boolean | Yes | Master switch for cluster mode |
| `node_id` | string | Recommended | Logical identifier for this node, used in cluster status and topology views |
| `region` | string | No | Region label (e.g. `us-east-1`); defaults to `unknown` and gates regional leader election |
| `peers` | array | Conditional | Static peer list (`host:port` per entry). Required if `discovery.enabled` is `false` |
| `gossip` | object | No | Memberlist gossip settings (see above) |
| `grpc` | object | No | gRPC counter sync settings (see above) |
| `discovery` | object | Conditional | Auto-discovery settings. Required if `peers` is empty |

***
