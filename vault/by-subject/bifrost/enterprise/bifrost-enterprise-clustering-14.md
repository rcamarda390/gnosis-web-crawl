---
title: "Clustering: Configuration Parameters"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Configuration Parameters."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-13", "bifrost-enterprise-clustering-15"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Configuration Parameters.

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| `mdns_service` | No | mDNS service type | `"_bifrost._tcp"` (default), `"_myapp._tcp"` |
| `dial_timeout` | No | Time to wait for mDNS responses | `"10s"` (default) |

<Warning>
  mDNS is designed for development and testing. For production, use Kubernetes, Consul, or etcd discovery.
</Warning>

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

## Troubleshooting

<Accordion title="mDNS services not discovered">
  **Symptoms**: Nodes don't discover each other via mDNS

  **Solutions**:

  * Verify mDNS is enabled on network (check firewall)
  * Ensure multicast is enabled on network interface
  * Check nodes are on same local network segment
  * Verify mDNS port 5353 is not blocked
  * Test mDNS resolution: `avahi-browse -a` (Linux) or `dns-sd -B` (macOS)
  * Increase `dial_timeout` if discovery is slow
</Accordion>

<Accordion title="Network address validation errors">
  **Symptoms**: "skipping invalid host address" warnings

  **Solutions**:

  * This is normal - mDNS returns network/broadcast addresses
  * mDNS automatically filters invalid addresses (127.x.x.x, \*.0, \*.255)
  * Check that nodes have valid non-loopback IP addresses
  * Ensure nodes are not using 127.0.0.1 for binding
  * Verify network interface has proper IP configuration
</Accordion>

<Accordion title="Discovery works but cluster unstable">
  **Symptoms**: Nodes discover then disconnect repeatedly

  **Solutions**:

  * mDNS has eventual consistency, allow time for propagation
  * Check gossip port accessibility between nodes
  * Verify network doesn't drop multicast packets
  * Consider using a more robust discovery method for production
  * Check for network congestion or packet loss
</Accordion>

***

## Docker Compose Deployment

Complete example using Kubernetes-style discovery with a shared config store:

```yaml theme={null}
version: '3.8'

services:
  postgres:
    image: postgres:14
    environment:
      POSTGRES_DB: bifrost
      POSTGRES_USER: bifrost
      POSTGRES_PASSWORD: bifrost_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - bifrost-net

  consul:
    image: hashicorp/consul:latest
    command: agent -dev -client=0.0.0.0
    ports:
      - "8500:8500"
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
      - postgres
      - consul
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
      - postgres
      - consul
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
      - postgres
      - consul
    networks:
      - bifrost-net

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - bifrost-1
      - bifrost-2
      - bifrost-3
    networks:
      - bifrost-net

volumes:
  postgres_data:

networks:
  bifrost-net:
    driver: bridge
```

**nginx.conf** for load balancing:
