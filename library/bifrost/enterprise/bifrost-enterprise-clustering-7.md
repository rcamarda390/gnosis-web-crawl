---
title: "Clustering: How It Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: How It Works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-8.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: How It Works.

## How It Works

1. On startup, each Bifrost node registers itself with Consul as a service instance (ID <service_name>-<hostname>-<gossip_port>, tagged bifrost, cluster), advertising its own address and gossip port.
2. Consul attaches a TCP health check to that registration, dialing the node's gossip port every 10s with a 5s timeout.
3. About 1 second after registering, the node queries Consul's catalog for all healthy instances of the same service_name and joins them via gossip.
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

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| consul_address | No | Consul agent address | "localhost:8500", "consul.service.consul:8500" (default: localhost:8500) |

> [!NOTE]
>
> Consul discovery automatically registers each node with a health check. The check is a TCP dial against the node's gossip port only (interval 10s, timeout 5s) - it does not check the gRPC port. A node can show healthy in Consul while still failing to form the gRPC application-state mesh; if the cluster looks unhealthy in the topology view despite Consul showing all nodes passing, check gRPC (10102) connectivity separately.

## Consul Authentication and TLS

consul_address is the only Consul-specific field in cluster_config.discovery - there is no config.json field for an ACL token, TLS client certificates, namespace, or datacenter. Bifrost builds its Consul client from the standard Consul Go client's default configuration, which reads these values directly from the process environment - so set the corresponding standard Consul environment variable on the Bifrost process to reach a Consul agent that requires ACLs, TLS, or a non-default namespace/datacenter. These are the same variables the Consul CLI and other official Consul clients read:

| Environment variable | Purpose |
| - | - |
| CONSUL_HTTP_TOKEN | ACL token sent with every request |
| CONSUL_HTTP_TOKEN_FILE | Path to a file containing the ACL token |
| CONSUL_HTTP_SSL | Set to true to connect over HTTPS |
| CONSUL_HTTP_SSL_VERIFY | Set to false to skip TLS certificate verification (not recommended in production) |
| CONSUL_CACERT | Path to the CA certificate file used to verify the Consul agent's TLS certificate |
| CONSUL_CAPATH | Path to a directory of CA certificates |
| CONSUL_CLIENT_CERT / CONSUL_CLIENT_KEY | Client certificate/key for mutual TLS |
| CONSUL_TLS_SERVER_NAME | Server name used for TLS verification (SNI) when it differs from the address |
| CONSUL_HTTP_AUTH | HTTP basic auth credentials, in username:password form |
| CONSUL_NAMESPACE | Consul Enterprise namespace to register and query against |
| CONSUL_PARTITION | Consul Enterprise admin partition |
| CONSUL_DATACENTER | Datacenter to target |

> [!WARNING]
>
> Set these on every node that uses discovery.type: "consul" - each node registers itself and queries Consul independently, so a missing token or CA file on one node causes that node's registration or discovery to fail even if the others are configured correctly.
