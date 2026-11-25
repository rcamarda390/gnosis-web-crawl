---
title: "Cluster"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/cluster.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cluster."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster-2.md
---

# Cluster

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/cluster.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cluster.

> Configure enterprise cluster mode in config.json using peers or automatic discovery

> [!WARNING]
>
> cluster_config is an enterprise capability. OSS builds ignore this section.

cluster_config enables multi-node Bifrost enterprise clustering. The type field selects how nodes form a cluster:

* mesh (default) - peer-to-peer membership over gossip, with optional automatic discovery. Requires nodes to reach each other directly.
* broker - every node makes a single outbound connection to a central broker that relays messages between nodes. Use this on platforms without peer-to-peer connectivity (e.g. Google Cloud Run). See Broker Mode below.

In mesh mode you can form a cluster in two ways:

* Define static peers (host:port)
* Enable discovery with one of: kubernetes, dns, udp, consul, etcd, mdns

> [!TIP]
>
> In mesh mode, at least one of peers or discovery.enabled: true must be configured when cluster_config.enabled is true. In broker mode, broker.address is required and peers/discovery/gossip are ignored.

## Minimal Runnable Configs

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "mdns",
      "service_name": "bifrost-cluster"
    }
  }
}
```

Use this for local testing. At startup, cluster init requires either:

* non-empty peers, or
* discovery.enabled: true

If neither is set, cluster initialization fails.

## Static Peers

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "region": "us-east-1",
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

> [!NOTE]
>
> For version 1.4.x - you will need to expose 10102 TCP port and 10101 UDP port for cluster discovery.

## Discovery Example (etcd)

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "region": "us-east-1",
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    },
    "discovery": {
      "enabled": true,
      "type": "etcd",
      "service_name": "bifrost-cluster",
      "etcd_endpoints": [
        "http://etcd-1:2379",
        "http://etcd-2:2379"
      ],
      "dial_timeout": "10s"
    }
  }
}
```

## Broker Mode

In broker mode, nodes do not connect to each other. Each node opens a single
outbound stream to a central broker process, which relays every message to all
other connected nodes and pushes roster updates. Because nodes only need
outbound connectivity, broker mode works on platforms where peer-to-peer
networking is unavailable, such as Google Cloud Run.

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "type": "broker",
    "region": "us-east-1",
    "broker": {
      "address": "broker.example.run.app:443",
      "tls": true,
      "auth_token": "your-shared-secret"
    }
  }
}
```

The same Bifrost binary runs as the broker when started with -mode=broker
(or BIFROST_MODE=broker). The broker process reads cluster_config.broker
from the same config.json and serves on broker.listen_port (default
50051); it runs no database, providers, or HTTP gateway.

> [!NOTE]
>
> All nodes must connect to the same broker process. Run the broker as a
> single instance (for Cloud Run, a service pinned to one instance with HTTP/2
> enabled). See [Enterprise Clustering → Broker Mode](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md)
> for the full deployment guide.

## cluster_config

| Field | Type | Description |
| - | - | - |
| enabled | boolean | Enables cluster mode |
| type | string | mesh (default) or broker |
| region | string | Region label for this node (defaults to "unknown" at runtime when omitted) |
| peers | array of strings | Static peer addresses in host:port format (mesh mode only) |
| gossip | object | Gossip/memberlist settings (mesh mode only) |
| discovery | object | Automatic node discovery settings (mesh mode only) |
| broker | object | Broker settings, used when type is broker |
