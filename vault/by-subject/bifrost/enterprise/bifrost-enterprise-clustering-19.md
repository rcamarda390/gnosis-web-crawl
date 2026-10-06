---
title: "Clustering: General Clustering Issues"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: General Clustering Issues."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-18"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: General Clustering Issues.

## General Clustering Issues

<Accordion title="Cluster forms but only has 1 member">
  **Symptoms**: Each node thinks it's the only member

  **Common Causes & Solutions**:

  * **Discovery not configured**: Verify `discovery.enabled: true` and `discovery.type` is set
  * **Service name mismatch**: Ensure all nodes have identical `service_name`
  * **Gossip port blocked**: Check firewall allows TCP port 10101 between nodes
  * **Discovery method issues**: See method-specific troubleshooting above
  * **Network isolation**: Verify nodes can reach each other on gossip port
</Accordion>

<Accordion title="Split brain - nodes form separate clusters">
  **Symptoms**: Nodes divided into separate clusters

  **Common Causes & Solutions**:

  * **Network partition**: Check network connectivity between all nodes
  * **Different discovery configs**: Ensure all nodes use same discovery settings
  * **Firewall blocking gossip**: Verify bidirectional connectivity on port 10101
  * **Discovery scoped incorrectly**: Check label selectors, DNS names, or address spaces
  * **Restart all nodes**: Sometimes requires simultaneous restart to reform cluster
</Accordion>

<Accordion title="High memory usage in cluster">
  **Symptoms**: Memory grows over time, especially in large clusters

  **Common Causes & Solutions**:

  * **Large gossip messages**: Check size of gossiped data
  * **Too many nodes**: Optimize for clusters with 3-7 nodes typically
  * **Message deduplication cache**: This is normal, cache TTL is 2 minutes
  * **Increase node resources**: Ensure adequate memory allocation
</Accordion>

<Accordion title="Cluster unstable - nodes flapping">
  **Symptoms**: Nodes repeatedly join and leave cluster

  **Common Causes & Solutions**:

## General Clustering Issues (cont. 1)

  * **Network instability**: Check for packet loss or high latency
  * **Resource constraints**: Ensure nodes have adequate CPU/memory
  * **Timeout too aggressive**: Increase `timeout_seconds` in gossip config
  * **Health check failures**: Review liveness probe configuration
  * **Discovery intervals**: Check discovery isn't running too frequently
</Accordion>

<Accordion title="Cannot broadcast messages to cluster">
  **Symptoms**: Broadcast queue errors, messages not propagating

  **Common Causes & Solutions**:

  * **Queue not initialized**: Check logs for initialization errors
  * **No active members**: Verify cluster has multiple healthy members
  * **Gossip port unreachable**: Test connectivity between all nodes
  * **Message too large**: Check size of broadcast messages
</Accordion>

**Key log messages to look for**:

```
✅ Successful cluster formation:
- "successfully joined X peers on startup"
- "cluster health: HEALTHY"
- "discovered X nodes"

⚠️ Warning signs:
- "no new nodes discovered"
- "failed to join cluster"
- "cluster health: NOT HEALTHY"
- "node marked as suspect"

❌ Errors:
- "discovery failed"
- "failed to broadcast"
- "timeout waiting for response"
```

## Health Check Endpoints

Monitor cluster health via HTTP endpoints:

```bash theme={null}
# Check if node is healthy
curl http://localhost:8080/health

# Get cluster status (if exposed)
curl http://localhost:8080/cluster/status

# Expected response shows all cluster members
{
  "local_node": "bifrost-remote-10101-...",
  "members": 3,
  "healthy_members": 3,
  "cluster_health": "HEALTHY"
}
```

***

This clustering implementation ensures Bifrost can handle enterprise-scale deployments with high availability, automatic service discovery, and intelligent traffic distribution across any infrastructure.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
