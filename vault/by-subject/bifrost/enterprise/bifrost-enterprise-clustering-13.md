---
title: "Clustering: Configuration Parameters"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Configuration Parameters."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-12", "bifrost-enterprise-clustering-14"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Configuration Parameters.

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| `udp_broadcast_port` | Yes | Port for broadcast discovery | `9999`, `8888` |
| `allowed_address_space` | Yes | CIDR ranges to limit discovery scope | `["192.168.1.0/24"]`, `["10.0.0.0/8", "172.16.0.0/12"]` |
| `dial_timeout` | No | Time to wait for responses | `"10s"` (default) |

<Warning>
  UDP broadcast discovery requires `allowed_address_space` to be configured. This prevents scanning arbitrary networks and limits discovery to trusted subnets.
</Warning>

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

<Note>
  Use `network_mode: bridge` (default) or `host` for UDP broadcast. Custom networks may not support broadcast.
</Note>

## Troubleshooting

<Accordion title="No nodes discovered via UDP broadcast">
  **Symptoms**: Discovery runs but finds 0 nodes

  **Solutions**:

  * Verify `allowed_address_space` includes node IP addresses
  * Check UDP broadcast port is open (firewall/security groups)
  * Ensure nodes are on same subnet/broadcast domain
  * Verify broadcast is enabled on network interface
  * Test with `tcpdump -i any -n udp port 9999`
  * Check Docker network mode supports broadcast (use bridge or host)
</Accordion>

<Accordion title="Address space filtering issues">
  **Symptoms**: "not in allowed address space" warnings

  **Solutions**:

  * Verify CIDR notation is correct (e.g., `192.168.1.0/24`)
  * Ensure `allowed_address_space` covers all node IPs
  * Check node IP addresses: `ip addr` or `ifconfig`
  * Remember to use network address, not host address
  * Test CIDR match online or with ipcalc
</Accordion>

<Accordion title="Permission denied on UDP port">
  **Symptoms**: "permission denied" or "address already in use"

  **Solutions**:

  * Check if another process is using the UDP broadcast port
  * Verify port number is > 1024 (non-privileged) or run as root
  * Use `netstat -tulpn | grep 9999` to check port usage
  * Change `udp_broadcast_port` to different value
  * Ensure firewall isn't blocking UDP on that port
</Accordion>

***

## mDNS Discovery

**Best for:** Local development, testing, zero-configuration setups

mDNS (Multicast DNS) provides zero-configuration service discovery on local networks. Perfect for development and testing without requiring any infrastructure setup.

## How It Works

1. Nodes advertise themselves via mDNS (Bonjour/Avahi)
2. Other nodes browse for mDNS services
3. Automatic discovery within the same local network
4. No DNS server or configuration required
5. Limited to local network segment

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "mdns",
      "service_name": "bifrost",
      "mdns_service": "_bifrost._tcp",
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
