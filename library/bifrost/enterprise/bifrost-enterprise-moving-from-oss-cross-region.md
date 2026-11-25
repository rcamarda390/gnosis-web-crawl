---
title: "Cross-region deployment"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/cross-region.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cross-region deployment."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-cross-region-2.md
---

# Cross-region deployment

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/cross-region.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cross-region deployment.

> Why Bifrost tolerates geographically distributed pods without putting database latency on the request path.

Bifrost is designed so that the database is not in the hot path of inference requests. This makes cross-region and multi-cloud deployments practical without taking a latency hit on every call.

## The DB is read once, then written asynchronously

On boot, each Bifrost pod loads its full config, governance state, virtual keys, and provider keys from PostgreSQL into memory. After boot, the request path never reads from the database. Routing, budgeting, rate limiting, key resolution, and provider dispatch all run against the in-memory snapshot, with cluster gossip and gRPC counter-sync keeping replicas coherent (see [Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md)).

Writes back to PostgreSQL (log rows, counter checkpoints, config changes) go through asynchronous queues. They do not block the inference response.

The practical consequence: you can run Bifrost pods in any region, even far from the PostgreSQL primary, and inference latency is unaffected. The DB only matters during pod startup and on the async write path.

## Recommended topologies

### Active-active across regions

```mermaid theme={null}
flowchart TB
    DISC{{"Service Discovery<br/>(etcd / Consul / global DNS)"}}
    subgraph RegionA["Region A"]
        BA["3 x Bifrost pods"]
        PGA[("PG primary")]
        BA -->|"boot read"| PGA
    end
    subgraph RegionB["Region B"]
        BB["3 x Bifrost pods"]
        PGB[("PG replica")]
        BB -->|"boot read"| PGB
    end
    BA <-.->|"register / discover"| DISC
    BB <-.->|"register / discover"| DISC
    PGA -.->|"streaming replication"| PGB
    BB -.->|"async writes to primary"| PGA
```

Each region serves its own client traffic. Region B pods boot from the local PG replica (read-only is fine for boot), and async writes route to the primary in Region A. RPO is bounded by your replication lag; cluster sync keeps governance counters convergent across regions over the gossip + gRPC transports.

### Geographically split clients, single PG

```mermaid theme={null}
flowchart TB
    PG[("PostgreSQL<br/>(any region)")]
    EU["Pods - EU"]
    US["Pods - US"]
    APAC["Pods - APAC"]
    EU -->|"boot read"| PG
    US -->|"boot read"| PG
    APAC -->|"boot read"| PG
    EU -.->|"async writes"| PG
    US -.->|"async writes"| PG
    APAC -.->|"async writes"| PG
```

A single PostgreSQL primary serves all regions. Pod boot pulls config once across the WAN (acceptable because it is infrequent); steady-state inference traffic never crosses the WAN to hit the DB. Async writes do cross the WAN, which is fine as long as the write queue can absorb it.
