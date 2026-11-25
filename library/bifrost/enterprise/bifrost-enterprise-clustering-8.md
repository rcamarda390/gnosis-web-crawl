---
title: "Clustering: Consul Authentication and TLS (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Consul Authentication and TLS (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-9.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Consul Authentication and TLS (cont. 1).

## Consul Authentication and TLS (cont. 1)

> [!NOTE]
>
> consul_address in config.json takes precedence over CONSUL_HTTP_ADDR - if consul_address is set (non-empty), Bifrost uses it and ignores CONSUL_HTTP_ADDR. CONSUL_HTTP_ADDR only takes effect when consul_address is omitted from config.json. All other settings (token, TLS, namespace, partition, datacenter) are read exclusively from their environment variables - there's no config.json equivalent to override them.

## Docker Compose with Consul

> [!WARNING]
>
> This example runs Consul with agent -dev, which disables ACLs and TLS and keeps all state in memory. It's fine for trying discovery out locally, but is not a production Consul deployment. A production setup needs a real multi-server Consul cluster with ACLs and TLS enabled, and the corresponding CONSUL_* environment variables set on each Bifrost node - see Consul Authentication and TLS.

```yaml theme={null}
version: '3.8'

services:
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
      - ./config-node1.json:/etc/bifrost/config.json
    ports:
      - "8080:8080"
    depends_on:
      - consul
    networks:
      - bifrost-net

  bifrost-2:
    image: <enterprise_repo_base_url>/bifrost:latest
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config-node2.json:/etc/bifrost/config.json
    ports:
      - "8081:8080"
    depends_on:
      - consul
    networks:
      - bifrost-net

  bifrost-3:
    image: <enterprise_repo_base_url>/bifrost:latest
    environment:
      - BIFROST_CONFIG=/etc/bifrost/config.json
    volumes:
      - ./config-node3.json:/etc/bifrost/config.json
    ports:
      - "8082:8080"
    depends_on:
      - consul
    networks:
      - bifrost-net

networks:
  bifrost-net:
    driver: bridge
```

## Troubleshooting

> [accordion] Failed to register with Consul
>
> Symptoms: "failed to register service with Consul" errors
>
> Solutions:
>
> * Verify Consul agent is accessible at configured address
> * Check Consul agent logs for registration errors
> * Ensure CONSUL_HTTP_TOKEN (or CONSUL_HTTP_TOKEN_FILE) is set on the Bifrost process to a token with write permissions if ACLs are enabled - see Consul Authentication and TLS
> * Verify network connectivity between Bifrost and Consul
> * Check firewall rules allow connections to port 8500

> [accordion] Services registered but not discovered
>
> Symptoms: Consul UI shows services but nodes don't join cluster
>
> Solutions:
>
> * Verify service_name matches across all nodes - a mismatch means nodes register into different catalog entries and never see each other
> * Check Consul service health checks are passing (the query only returns healthy instances)
> * Ensure the gossip port (10101) is reachable between nodes - this is what both Consul's health check and the actual gossip join use
> * Verify CONSUL_DATACENTER (and CONSUL_NAMESPACE/CONSUL_PARTITION on Consul Enterprise) is either unset or set to the same value on every node - Bifrost's Consul client scopes both registration and catalog queries to whatever these env vars resolve to, so a node with a different value registers into, and queries, an entirely different partition of the catalog
> * Check for DNS resolution issues if using service DNS names
> * If nodes only just started, allow up to a minute - discovery polls on an adaptive interval starting at 1 minute, not continuously
