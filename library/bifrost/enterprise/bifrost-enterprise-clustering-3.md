---
title: "Clustering: gRPC Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: gRPC Configuration."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-4.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: gRPC Configuration.

## gRPC Configuration

The gRPC transport carries all application messages and counter sync between nodes. It is enabled automatically whenever cluster_config.enabled is true; configuration is optional.

| Field | Description | Default |
| - | - | - |
| port | TCP port for the cluster gRPC server | 10102 |
| dial_timeout_seconds | Timeout when dialing a peer for gRPC | 5 |

If you omit the grpc block entirely, both defaults apply. Override only when the defaults conflict with your environment (e.g. another service already binding 10102).

## Top-level Fields

| Field | Type | Required | Description |
| - | - | - | - |
| enabled | boolean | Yes | Master switch for cluster mode |
| node_id | string | Recommended | Logical identifier for this node, used in cluster status and topology views |
| region | string | No | Region label (e.g. us-east-1); defaults to unknown and gates regional leader election |
| peers | array | Conditional | Static peer list (host:port per entry). Required if discovery.enabled is false |
| gossip | object | No | Memberlist gossip settings (see above) |
| grpc | object | No | gRPC counter sync settings (see above) |
| discovery | object | Conditional | Auto-discovery settings. Required if peers is empty |

## Broker Mode

The default mesh clustering described above is peer-to-peer: every node must
accept inbound gossip and gRPC connections from every other node. Some
environments do not allow that. Google Cloud Run, for example, gives each
instance only a single inbound serving port, ephemeral instances with no
stable addresses, and no instance-to-instance networking - so memberlist
gossip and the gRPC mesh cannot form.

Broker mode solves this. Instead of connecting to each other, every node
makes a single outbound connection to a central broker process. The
broker is a pure relay: a message received from one node is fanned out to all
other connected nodes. The broker also pushes a roster (the list of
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

Because nodes only need outbound connectivity, broker mode runs on any
platform that can make an outbound gRPC connection.

## How it differs from mesh mode

| Aspect | Mesh mode | Broker mode |
| - | - | - |
| Connectivity | Every node connects to every node | Each node makes one outbound connection to the broker |
| Membership | memberlist gossip | Roster pushed by the broker |
| Discovery | 6 discovery methods | Not used - the broker is the rendezvous point |
| Ports on a node | 10101/TCP+UDP, 10102/TCP inbound | None - outbound only |
| Leader election | Deterministic over gossip members | Deterministic over the broker roster (same algorithm) |
| Entity replication | Over the gRPC mesh | Over the broker relay - identical entity types |
