---
title: "Clustering: Broker Mode"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Broker Mode."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-3", "bifrost-enterprise-clustering-5"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Broker Mode.

## Broker Mode

The default `mesh` clustering described above is peer-to-peer: every node must
accept inbound gossip and gRPC connections from every other node. Some
environments do not allow that. **Google Cloud Run**, for example, gives each
instance only a single inbound serving port, ephemeral instances with no
stable addresses, and no instance-to-instance networking - so memberlist
gossip and the gRPC mesh cannot form.

**Broker mode** solves this. Instead of connecting to each other, every node
makes a single **outbound** connection to a central **broker** process. The
broker is a pure relay: a message received from one node is fanned out to all
other connected nodes. The broker also pushes a **roster** (the list of
connected node IDs) to every node.

```mermaid theme={null}
flowchart LR
    A["Node A<br/>(Cloud Run)"] -->|outbound stream| B["Broker<br/>(relay)"]
    C["Node B<br/>(Cloud Run)"] -->|outbound stream| B
    D["Node C<br/>(Cloud Run)"] -->|outbound stream| B
    B -.->|fan-out| A
    B -.->|fan-out| C
    B -.->|fan-out| D
```

A message from Node A travels to the broker, which forwards it to Node B and Node C (never back to A).

Because nodes only need **outbound** connectivity, broker mode runs on any
platform that can make an outbound gRPC connection.

## How it differs from mesh mode

| Aspect | Mesh mode | Broker mode |
| - | - | - |
| Connectivity | Every node connects to every node | Each node makes one outbound connection to the broker |
| Membership | memberlist gossip | Roster pushed by the broker |
| Discovery | 6 discovery methods | Not used - the broker is the rendezvous point |
| Ports on a node | `10101/TCP+UDP`, `10102/TCP` inbound | None - outbound only |
| Leader election | Deterministic over gossip members | Deterministic over the broker roster (same algorithm) |
| Entity replication | Over the gRPC mesh | Over the broker relay - identical entity types |

## Broker-mode synchronization performance

Broker mode separates cluster traffic into dedicated lanes for general messages,
heartbeats, governance usage, KV-store updates, circuit-breaker events,
load-balancer logs, and diagnostics. This prevents heavy traffic in one lane from
blocking a different kind of cluster traffic.

However, all messages of the same type addressed to a node share that node's
corresponding broker stream:

```text theme={null}
Node B ─┐
Node C ─┼──> Node A's governance stream
Node D ─┘
```

Mesh mode instead has a separate stream between each pair of nodes. As a result,
slow processing or heavy traffic from one peer can delay same-lane messages from
other peers in broker mode. Broker mode may therefore synchronize more slowly
than mesh mode under contention. Use mesh mode when the environment permits
direct node-to-node connectivity and maximum synchronization performance is
required.

Leadership in broker mode uses the **same deterministic rule** as mesh mode:
the lexicographically-smallest node ID in the roster is the leader. Every node
computes this independently from the roster the broker pushes, so there is
nothing to configure and no broker-side election.

## Configuration

Nodes run in broker mode by setting `cluster_config.type` to `broker` and
pointing at the broker address:

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "type": "broker",
    "region": "us-east-1",
    "broker": {
      "address": "broker.example.run.app:443",
      "tls": true,
      "auth_token": "your-shared-secret"
    }
  }
}
```

See the [config.json cluster reference](/deployment-guides/config-json/cluster#broker-mode)
for the full field list.
