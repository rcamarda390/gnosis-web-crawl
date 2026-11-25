---
title: "Clustering"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-2.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering.

> Enterprise-grade high-availability clustering with automatic service discovery, intelligent traffic distribution, and gossip-based state synchronization for production deployments.

## Overview

Bifrost Clustering delivers production-ready high availability through a peer-to-peer network architecture with automatic service discovery. The clustering system uses gossip protocols to maintain consistent state across nodes while providing seamless scaling, automatic failover, and zero-downtime deployments.

### Why Clustering Matters

Modern AI gateway deployments require robust infrastructure to handle production workloads:

| Challenge | Impact | Clustering Solution |
| - | - | - |
| Single Point of Failure | Complete service outage if gateway fails | Distributed architecture with automatic failover |
| Traffic Spikes | Performance degradation under high load | Dynamic load distribution across multiple nodes |
| Provider Rate Limits | Request throttling and service interruption | Distributed rate limit tracking across cluster |
| Regional Latency | Poor user experience in distant regions | Geographic distribution with local processing |
| Maintenance Windows | Service downtime during updates | Rolling updates with zero-downtime deployment |
| Capacity Planning | Over/under-provisioning resources | Elastic scaling based on real-time demand |

### Core Features

| Feature | Description |
| - | - |
| Automatic Service Discovery | 6 discovery methods for any infrastructure (K8s, Consul, etcd, DNS, UDP, mDNS) |
| Peer-to-Peer Architecture | No single point of failure with equal node participation |
| Gossip-Based State Sync | Real-time synchronization of traffic patterns and limits |
| Automatic Failover | Seamless traffic redistribution when nodes fail |
| Zero-Downtime Updates | Rolling deployments without service interruption |

## Peer-to-Peer Network Design

Bifrost clustering uses a peer-to-peer (P2P) network where all nodes are equal participants. Each node:

* Discovers peers automatically using the configured discovery method
* Receives application state and counter updates over gRPC
* Tracks cluster membership and node liveness over a memberlist gossip layer
* Handles failover automatically

## Cluster Communication

Bifrost uses two transports for different responsibilities. Membership and node-liveness signals run over a memberlist gossip layer; everything else (configuration changes, governance counters, routing rules, all replicated entity types) travels over a dedicated gRPC channel.

| Transport | Default port | Carries |
| - | - | - |
| Memberlist gossip | 10101 (TCP + UDP) | Cluster membership, node join/leave, liveness probes, region metadata |
| gRPC counter sync | 10102 (TCP) | Application messages: governance usage counters, config sync, routing rules, virtual keys, providers, RBAC, MCP tools, pricing, auth config, and 25+ other replicated entity types |

This split lets membership churn (joins, leaves, failure detection) stay isolated from the higher-volume application message stream, and lets each transport be tuned, scaled, and observed independently. The gRPC layer was introduced in v1.4.0; before then, all traffic ran over gossip.

#### Application messages and entity types

Each replicated message carries an EntityType identifying the kind of state being broadcast. Bifrost replicates 30+ entity types across the cluster, including: model catalog, virtual keys, providers, governance counters, routing rules, RBAC, MCP tools and Virtual MCPs, pricing and pricing overrides, access profiles, prompt deployments, auth configuration, and cluster diagnostics. See the Replicated Entity Types reference for the complete list.

#### Message dedup and invalidation

Each broadcast carries a unique message ID and a SentAt timestamp. Receivers run a deduper (default 5-minute TTL) keyed by message ID, so a node that has already processed a given message ignores re-broadcasts of the same ID. When a newer message with the same ID arrives, the existing entry is invalidated and replaced.

Convergence: All nodes converge to the same state within seconds with eventual consistency guarantees.
