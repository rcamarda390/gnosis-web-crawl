---
title: "Clustering: Configuration Parameters"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Configuration Parameters."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-7", "bifrost-enterprise-clustering-9"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Configuration Parameters.

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| `consul_address` | No | Consul agent address | `"localhost:8500"`, `"consul.service.consul:8500"` (default: `localhost:8500`) |

<Note>
  Consul discovery automatically registers each node with a health check. The check is a **TCP dial against the node's gossip port only** (interval 10s, timeout 5s) - it does not check the gRPC port. A node can show healthy in Consul while still failing to form the gRPC application-state mesh; if the cluster looks unhealthy in the topology view despite Consul showing all nodes passing, check gRPC (`10102`) connectivity separately.
</Note>

## Consul Authentication and TLS

`consul_address` is the only Consul-specific field in `cluster_config.discovery` - there is no `config.json` field for an ACL token, TLS client certificates, namespace, or datacenter. Bifrost builds its Consul client from the standard Consul Go client's default configuration, which reads these values directly from the process environment - so set the corresponding standard Consul environment variable on the Bifrost process to reach a Consul agent that requires ACLs, TLS, or a non-default namespace/datacenter. These are the same variables the Consul CLI and other official Consul clients read:

| Environment variable | Purpose |
| - | - |
| `CONSUL_HTTP_TOKEN` | ACL token sent with every request |
| `CONSUL_HTTP_TOKEN_FILE` | Path to a file containing the ACL token |
| `CONSUL_HTTP_SSL` | Set to `true` to connect over HTTPS |
| `CONSUL_HTTP_SSL_VERIFY` | Set to `false` to skip TLS certificate verification (not recommended in production) |
| `CONSUL_CACERT` | Path to the CA certificate file used to verify the Consul agent's TLS certificate |
| `CONSUL_CAPATH` | Path to a directory of CA certificates |
| `CONSUL_CLIENT_CERT` / `CONSUL_CLIENT_KEY` | Client certificate/key for mutual TLS |
| `CONSUL_TLS_SERVER_NAME` | Server name used for TLS verification (SNI) when it differs from the address |
| `CONSUL_HTTP_AUTH` | HTTP basic auth credentials, in `username:password` form |
| `CONSUL_NAMESPACE` | Consul Enterprise namespace to register and query against |
| `CONSUL_PARTITION` | Consul Enterprise admin partition |
| `CONSUL_DATACENTER` | Datacenter to target |

<Warning>
  Set these on every node that uses `discovery.type: "consul"` - each node registers itself and queries Consul independently, so a missing token or CA file on one node causes that node's registration or discovery to fail even if the others are configured correctly.
</Warning>

## Consul Authentication and TLS (cont. 1)

<Note>
  `consul_address` in `config.json` takes precedence over `CONSUL_HTTP_ADDR` - if `consul_address` is set (non-empty), Bifrost uses it and ignores `CONSUL_HTTP_ADDR`. `CONSUL_HTTP_ADDR` only takes effect when `consul_address` is omitted from `config.json`. All other settings (token, TLS, namespace, partition, datacenter) are read exclusively from their environment variables - there's no config.json equivalent to override them.
</Note>
