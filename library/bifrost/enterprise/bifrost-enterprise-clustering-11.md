---
title: "Clustering: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-10.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-12.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

> [accordion] DNS lookup errors
>
> Symptoms: "dns lookup error" in logs, no nodes discovered
>
> Solutions:
>
> * Verify DNS names are resolvable: nslookup bifrost-cluster.local
> * Check DNS server is accessible from Bifrost nodes
> * Verify /etc/resolv.conf has correct nameserver
> * Test DNS resolution from inside container if using Docker
> * Check for DNS caching issues (try flushing DNS cache)

> [accordion] No nodes discovered via DNS
>
> Symptoms: DNS resolves but cluster has 0 members
>
> Solutions:
>
> * Verify DNS returns multiple A records (not CNAME)
> * Check that returned IPs are correct and reachable
> * Ensure bind_port matches actual gossip port on nodes
> * Verify nodes are listening on returned IP addresses
> * Use dig or nslookup to verify DNS response format

> [accordion] Nodes discovered but can't connect
>
> Symptoms: IPs discovered but gossip connection fails
>
> Solutions:
>
> * Verify gossip port (10101) and gRPC port (10102) are open on all nodes
> * Check firewall rules between nodes
> * Ensure nodes are listening on correct network interface
> * Verify IP addresses match node's actual network addresses
> * Test connectivity: telnet <ip> 10101

## UDP Broadcast Discovery

Best for: Local network deployments, on-premise infrastructure, development clusters

UDP broadcast discovery automatically finds nodes on the same local network using broadcast packets. No external dependencies required.

## How It Works

1. Nodes broadcast UDP discovery beacons on configured port
2. Other nodes on the same network respond with acknowledgments
3. Nodes discover each other's IP addresses automatically
4. Limited to nodes on the same broadcast domain (subnet)
5. Requires allowed_address_space for security

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "udp",
      "service_name": "bifrost-cluster",
      "udp_broadcast_port": 9999,
      "allowed_address_space": [
        "192.168.1.0/24",
        "10.0.0.0/8"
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
| udp_broadcast_port | Yes | Port for broadcast discovery | 9999, 8888 |
| allowed_address_space | Yes | CIDR ranges to limit discovery scope | ["192.168.1.0/24"], ["10.0.0.0/8", "172.16.0.0/12"] |
| dial_timeout | No | Time to wait for responses | "10s" (default) |

> [!WARNING]
>
> UDP broadcast discovery requires allowed_address_space to be configured. This prevents scanning arbitrary networks and limits discovery to trusted subnets.

## Docker Compose Example

```yaml theme={null}
version: '3.8'

services:
  bifrost-1:
    image: <enterprise_repo_base_url>/bifrost:latest
    network_mode: bridge
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8080:8080"
      - "9999:9999/udp"
      - "10101:10101"
      - "10102:10102"

  bifrost-2:
    image: <enterprise_repo_base_url>/bifrost:latest
    network_mode: bridge
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8081:8080"
      - "9999:9999/udp"
      - "10101:10101"
      - "10102:10102"

  bifrost-3:
    image: <enterprise_repo_base_url>/bifrost:latest
    network_mode: bridge
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config.json:/etc/bifrost/config.json
    ports:
      - "8082:8080"
      - "9999:9999/udp"
      - "10101:10101"
      - "10102:10102"
```

> [!NOTE]
>
> Use network_mode: bridge (default) or host for UDP broadcast. Custom networks may not support broadcast.
