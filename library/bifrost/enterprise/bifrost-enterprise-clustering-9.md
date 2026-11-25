---
title: "Clustering: Troubleshooting (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Troubleshooting (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-10.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Troubleshooting (cont. 1).

## Troubleshooting (cont. 1)

> [accordion] Health checks failing
>
> Symptoms: Services show as critical in Consul UI
>
> Solutions:
>
> * The check only dials the node's gossip port (10101) over TCP - gRPC (10102) reachability does not affect this check, so don't spend time on gRPC connectivity for this specific symptom
> * Check Consul agent can reach node's gossip port (10101) - firewalls/NetworkPolicies/security groups between the Consul agent and Bifrost nodes are the usual cause
> * The check uses a 10s interval and 5s timeout by default; a node that's healthy but briefly unresponsive under load can flap critical - review Bifrost logs for startup or resource-pressure errors around the same time
> * Ensure nodes have correct IP addresses registered (check service.Address/service.ServiceAddress in Consul's catalog against the node's actual reachable IP)
> * Remember a critical check auto-deregisters the node after 30 seconds - if a node keeps reappearing and disappearing, look for the underlying cause (network flakiness, resource exhaustion) rather than the deregistration itself, which is expected behavior

## etcd Discovery

Best for: etcd-based distributed systems, existing etcd infrastructure

etcd discovery uses etcd's distributed key-value store for service registration and discovery. Perfect for environments already using etcd or requiring strong consistency.

## How It Works

1. Each Bifrost node registers itself in etcd with a lease
2. Nodes maintain lease through keepalive messages
3. Nodes query etcd prefix to discover other instances
4. Failed nodes' leases expire and are automatically removed
5. Provides strongly consistent service registry

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "etcd",
      "service_name": "bifrost-cluster",
      "etcd_endpoints": [
        "http://etcd-1:2379",
        "http://etcd-2:2379",
        "http://etcd-3:2379"
      ],
      "dial_timeout": "10s"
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
| etcd_endpoints | Yes | Array of etcd endpoint URLs | ["http://localhost:2379"], ["https://etcd1:2379", "https://etcd2:2379"] |
| dial_timeout | No | Connection timeout | "10s" (default), "30s" |

> [!NOTE]
>
> Each node registers under /services/{service_name}/{node_id} with a 30-second TTL lease.

## Docker Compose with etcd

```yaml theme={null}
version: '3.8'

services:
  etcd:
    image: quay.io/coreos/etcd:latest
    command:
      - etcd
      - --advertise-client-urls=http://etcd:2379
      - --listen-client-urls=http://0.0.0.0:2379
      - --listen-peer-urls=http://0.0.0.0:2380
      - --initial-cluster=etcd=http://etcd:2380
      - --initial-advertise-peer-urls=http://etcd:2380
    ports:
      - "2379:2379"
      - "2380:2380"
    networks:
      - bifrost-net

  bifrost-1:
    image: <enterprise_repo_base_url>/bifrost:latest
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8080:8080"
    depends_on:
      - etcd
    networks:
      - bifrost-net

  bifrost-2:
    image: <enterprise_repo_base_url>/bifrost:latest
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8081:8080"
    depends_on:
      - etcd
    networks:
      - bifrost-net

  bifrost-3:
    image: <enterprise_repo_base_url>/bifrost:latest
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8082:8080"
    depends_on:
      - etcd
    networks:
      - bifrost-net

networks:
  bifrost-net:
    driver: bridge
```
