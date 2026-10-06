---
title: "Clustering: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Troubleshooting."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-6", "bifrost-enterprise-clustering-8"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

<Accordion title="Pods not discovering each other">
  **Symptoms**: Cluster shows only 1 member, pods running in isolation

  **Solutions**:

  * Verify ServiceAccount has RBAC permissions to list pods
  * Check label selector matches pod labels exactly
  * Ensure namespace is correct (defaults to "default")
  * Verify gossip port (10101) and gRPC port (10102) are not blocked by NetworkPolicies
  * Check logs for "error listing pods" messages
</Accordion>

<Accordion title="Permission denied errors">
  **Symptoms**: "error getting kubernetes config" or "forbidden" errors

  **Solutions**:

  * Create ServiceAccount for Bifrost pods
  * Create Role with `get`, `list`, `watch` permissions on pods
  * Create RoleBinding linking ServiceAccount to Role
  * Verify RBAC is enabled in cluster
</Accordion>

<Accordion title="Cluster forms but nodes show as unhealthy">
  **Symptoms**: Nodes discovered but marked as "suspect" or "dead"

  **Solutions**:

  * Verify gossip port (10101) and gRPC port (10102) are accessible between pods
  * Check for NetworkPolicies blocking pod-to-pod communication
  * Increase `timeout_seconds` in gossip config if network is slow
  * Verify pods are in Running state with `kubectl get pods`
</Accordion>

***

## Consul Discovery

**Best for:** Consul service mesh environments, and environments where the Consul agent lives in a non-default datacenter, namespace, or partition (set via standard `CONSUL_*` environment variables - see [Consul Authentication and TLS](#consul-authentication-and-tls))

Consul discovery integrates with HashiCorp Consul for service registration and discovery. Ideal for environments already using Consul for service mesh or service discovery.

<Note>
  Consul is external infrastructure - it is not bundled with the Bifrost image and Bifrost does not run or manage a Consul agent for you. You need a reachable Consul deployment (your own, or one your organization already operates) before enabling this discovery type. Bifrost acts only as a Consul client: each node registers itself with, and queries, the Consul agent at `consul_address`.
</Note>

## How It Works

1. On startup, each Bifrost node registers itself with Consul as a service instance (ID `<service_name>-<hostname>-<gossip_port>`, tagged `bifrost`, `cluster`), advertising its own address and **gossip** port.
2. Consul attaches a TCP health check to that registration, dialing the node's gossip port every 10s with a 5s timeout.
3. About 1 second after registering, the node queries Consul's catalog for all healthy instances of the same `service_name` and joins them via gossip.
4. Discovery keeps running in the background on an adaptive interval - starting at 1 minute, doubling (up to a 30-minute ceiling) each time a poll finds no new peers, and resetting straight back to 1 minute if cluster health degrades or the member count drops. A node with no peers yet always retries at the 1-minute floor rather than backing off, so it converges quickly once others appear.
5. If a node's check goes critical (e.g. it crashes or is network-partitioned), Consul removes it from the catalog automatically 30 seconds later. A node that shuts down gracefully deregisters itself immediately instead of waiting out that window.

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "consul",
      "service_name": "bifrost-cluster",
      "consul_address": "consul.service.consul:8500"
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
