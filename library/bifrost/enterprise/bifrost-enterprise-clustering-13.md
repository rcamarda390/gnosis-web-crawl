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
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-12.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-14.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

> [accordion] mDNS services not discovered
>
> Symptoms: Nodes don't discover each other via mDNS
>
> Solutions:
>
> * Verify mDNS is enabled on network (check firewall)
> * Ensure multicast is enabled on network interface
> * Check nodes are on same local network segment
> * Verify mDNS port 5353 is not blocked
> * Test mDNS resolution: avahi-browse -a (Linux) or dns-sd -B (macOS)
> * Increase dial_timeout if discovery is slow

> [accordion] Network address validation errors
>
> Symptoms: "skipping invalid host address" warnings
>
> Solutions:
>
> * This is normal - mDNS returns network/broadcast addresses
> * mDNS automatically filters invalid addresses (127.x.x.x, \*.0, \*.255)
> * Check that nodes have valid non-loopback IP addresses
> * Ensure nodes are not using 127.0.0.1 for binding
> * Verify network interface has proper IP configuration

> [accordion] Discovery works but cluster unstable
>
> Symptoms: Nodes discover then disconnect repeatedly
>
> Solutions:
>
> * mDNS has eventual consistency, allow time for propagation
> * Check gossip port accessibility between nodes
> * Verify network doesn't drop multicast packets
> * Consider using a more robust discovery method for production
> * Check for network congestion or packet loss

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

nginx.conf for load balancing:

## Docker Compose Deployment (cont. 1)

```nginx theme={null}
events {
    worker_connections 1024;
}

http {
    upstream bifrost_cluster {
        least_conn;
        server bifrost-1:8080 max_fails=3 fail_timeout=30s;
        server bifrost-2:8080 max_fails=3 fail_timeout=30s;
        server bifrost-3:8080 max_fails=3 fail_timeout=30s;
    }

    server {
        listen 80;

        location / {
            proxy_pass http://bifrost_cluster;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Timeouts
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        location /health {
            access_log off;
            return 200 "healthy\n";
            add_header Content-Type text/plain;
        }
    }
}
```
