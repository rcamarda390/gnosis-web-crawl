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
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-11.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-13.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

> [accordion] No nodes discovered via UDP broadcast
>
> Symptoms: Discovery runs but finds 0 nodes
>
> Solutions:
>
> * Verify allowed_address_space includes node IP addresses
> * Check UDP broadcast port is open (firewall/security groups)
> * Ensure nodes are on same subnet/broadcast domain
> * Verify broadcast is enabled on network interface
> * Test with tcpdump -i any -n udp port 9999
> * Check Docker network mode supports broadcast (use bridge or host)

> [accordion] Address space filtering issues
>
> Symptoms: "not in allowed address space" warnings
>
> Solutions:
>
> * Verify CIDR notation is correct (e.g., 192.168.1.0/24)
> * Ensure allowed_address_space covers all node IPs
> * Check node IP addresses: ip addr or ifconfig
> * Remember to use network address, not host address
> * Test CIDR match online or with ipcalc

> [accordion] Permission denied on UDP port
>
> Symptoms: "permission denied" or "address already in use"
>
> Solutions:
>
> * Check if another process is using the UDP broadcast port
> * Verify port number is > 1024 (non-privileged) or run as root
> * Use netstat -tulpn | grep 9999 to check port usage
> * Change udp_broadcast_port to different value
> * Ensure firewall isn't blocking UDP on that port

## mDNS Discovery

Best for: Local development, testing, zero-configuration setups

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

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| mdns_service | No | mDNS service type | "_bifrost._tcp" (default), "_myapp._tcp" |
| dial_timeout | No | Time to wait for mDNS responses | "10s" (default) |

> [!WARNING]
>
> mDNS is designed for development and testing. For production, use Kubernetes, Consul, or etcd discovery.

## Local Development Example

```bash theme={null}
# Start first node
docker run -p 8080:8080 -p 10101:10101 -p 10201:10102 \
  -v $(pwd)/config-mdns.json:/etc/bifrost/config.json \
  <enterprise_repo_base_url>/bifrost:latest

# Start second node (discovers first automatically)
docker run -p 8081:8080 -p 10111:10101 -p 10211:10102 \
  -v $(pwd)/config-mdns.json:/etc/bifrost/config.json \
  <enterprise_repo_base_url>/bifrost:latest

# Start third node (discovers both automatically)
docker run -p 8082:8080 -p 10121:10101 -p 10221:10102 \
  -v $(pwd)/config-mdns.json:/etc/bifrost/config.json \
  <enterprise_repo_base_url>/bifrost:latest
```
