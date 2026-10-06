---
title: "Clustering: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Troubleshooting."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-10", "bifrost-enterprise-clustering-12"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

<Accordion title="Failed to create etcd client">
  **Symptoms**: "etcd client error" on startup

  **Solutions**:

  * Verify etcd endpoints are accessible
  * Check URL format (http\:// or https\://)
  * Ensure etcd cluster is healthy and running
  * Verify network connectivity to etcd endpoints
  * Check firewall rules allow connections to port 2379
  * Increase `dial_timeout` if network is slow
</Accordion>

<Accordion title="Failed to register with etcd">
  **Symptoms**: "failed to register with etcd" errors

  **Solutions**:

  * Verify etcd cluster is accepting writes
  * Check etcd cluster has available space
  * Ensure authentication credentials if etcd has auth enabled
  * Review etcd logs for permission or quota errors
  * Verify node can resolve etcd hostnames
</Accordion>

<Accordion title="Lease keepalive failures">
  **Symptoms**: Nodes repeatedly registering/deregistering

  **Solutions**:

  * Check network stability between nodes and etcd
  * Verify etcd cluster is not overloaded
  * Monitor etcd metrics for high latency
  * Increase lease TTL if network has high latency
  * Check for etcd leader election issues
</Accordion>

***

## DNS Discovery

**Best for:** Traditional infrastructure, static node addresses, cloud DNS services

DNS discovery uses standard DNS resolution to discover cluster nodes. Works with any DNS server and is ideal for static deployments or cloud environments with DNS integration.

## How It Works

1. Configure DNS A records or SRV records for cluster nodes
2. Bifrost queries DNS to resolve configured names
3. All returned IP addresses are treated as potential cluster members
4. Supports multiple DNS names for different node groups
5. Works with internal DNS, cloud DNS, or public DNS

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "dns",
      "service_name": "bifrost-cluster",
      "dns_names": [
        "bifrost-cluster.local",
        "bifrost-nodes.internal.company.com"
      ],
      "bind_port": 10101
    },
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    }
  }
}
```

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| `dns_names` | Yes | Array of DNS names to resolve | `["bifrost.local"]`, `["node1.local", "node2.local", "node3.local"]` |
| `bind_port` | No | Port appended to discovered IPs | `10101` (default) |

<Tip>
  DNS discovery is passive - it doesn't register nodes. You must manage DNS records externally (via DNS server, cloud DNS, or Kubernetes DNS).
</Tip>
