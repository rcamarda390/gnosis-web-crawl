---
title: "Cross-region deployment: Service discovery is the critical piece"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/cross-region.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cross-region deployment: Service discovery is the critical piece."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-cross-region.md
---

# Cross-region deployment

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/cross-region.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cross-region deployment: Service discovery is the critical piece.

## Service discovery is the critical piece

Cross-region clustering requires a discovery layer that pods can reach from every region to find their peers and join the gossip mesh. Single-region defaults like Kubernetes-scoped discovery, UDP broadcast, or mDNS cannot cross region boundaries - they're physically scoped to one cluster or one broadcast domain.

Bifrost ships [six discovery methods](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md); for cross-region deployments only three of them work:

| Method | Why it fits cross-region |
| - | - |
| etcd | Strong consistency, globally reachable from every region, leases automatically reap dead nodes. Run a multi-region etcd cluster (or a single highly-available etcd) as the registry. See [etcd discovery](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md). |
| Consul | HashiCorp Consul's multi-datacenter federation is a natural fit: each region registers against the local Consul, federation propagates membership across DCs. See [Consul discovery](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md). |
| DNS | Works if you publish a globally-resolvable SRV or A record covering all regions (e.g., Route 53 cross-region). Simpler than etcd/Consul but offers no health-check loop of its own; dead pods linger in DNS until TTL expires. |

> [!WARNING]
>
> Picking the wrong discovery method is the most common cross-region failure: pods boot, load their config, run inference correctly, but never join the cross-region cluster - so governance counters and config sync don't converge globally. If you see regions operating as independent clusters, check the discovery configuration first.

The discovery layer itself should be highly available and reachable from every region:

## Service discovery is the critical piece (cont. 1)

* etcd: 3 or 5 nodes spread across regions (an odd number for quorum). Treat it like any other consensus system.
* Consul: at least one Consul server per region, federated. Clients on each Bifrost host point to the local Consul agent.
* DNS: a managed global DNS service (Route 53, Cloud DNS, Azure DNS) with low TTLs on the discovery records.

## What still needs cross-region planning

* Provider endpoints. Choose providers and provider regions that match your pods' regions to keep upstream latency low.
* Vector store and guardrails. Both should be co-located with the pods that call them.
* Cluster gossip / gRPC. Memberlist (10101/TCP+UDP) and counter-sync (10102/TCP) must be reachable peer-to-peer across regions. Latency between cluster nodes affects convergence time, not request latency.
* Discovery reachability. The etcd / Consul / DNS endpoint must be resolvable and reachable from every region. Network ACLs that lock discovery to a single VPC will silently break cross-region joins.
* Object storage region. Place buckets close to your dashboard users or close to the pods doing the writes, depending on whether read or write throughput dominates.

See [Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for the gRPC/gossip port layout and [Sizing](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-sizing.md) for per-region pod counts.
