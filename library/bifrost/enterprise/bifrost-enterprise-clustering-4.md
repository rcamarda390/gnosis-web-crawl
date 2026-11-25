---
title: "Clustering: Broker-mode synchronization performance"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Broker-mode synchronization performance."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-5.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Broker-mode synchronization performance.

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

Leadership in broker mode uses the same deterministic rule as mesh mode:
the lexicographically-smallest node ID in the roster is the leader. Every node
computes this independently from the roster the broker pushes, so there is
nothing to configure and no broker-side election.

## Configuration

Nodes run in broker mode by setting cluster_config.type to broker and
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

See the [config.json cluster reference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md)
for the full field list.

## Running the broker

The broker is not a separate binary - the same Bifrost Enterprise image
runs as the broker when started with the -mode=broker flag (or the
BIFROST_MODE=broker environment variable):

```bash theme={null}
bifrost-enterprise -mode=broker -app-dir /app/data
```

In broker mode the process branches before the normal server bootstrap: it starts
only the relay gRPC server and runs no database, providers, plugins, or
HTTP gateway. It reads cluster_config.broker from the same config.json and
serves on broker.listen_port (default 50051). A standard gRPC health
service is registered for readiness probes.

## Deploying on Cloud Run

> [!WARNING]
>
> All nodes must connect to the same broker process. Fan-out cannot span
> multiple broker instances, so the broker must run as a single instance.

Broker service:

* Deploy as a Cloud Run service with min-instances=1 and max-instances=1.
* Enable HTTP/2 (end-to-end) so gRPC works.
* Expose on :443; nodes use the service URL as broker.address with tls: true.
* Set the Cloud Run container port to 50051 so it matches
  cluster_config.broker.listen_port, or override listen_port to 8080 to
  match Cloud Run's default $PORT.
* Set auth_token so only your nodes can connect.

Node services:

* Deploy normally - they only need outbound access to the broker URL.
* Set cluster_config.type to broker and broker.address to the broker URL.

> [!NOTE]
>
> Cloud Run caps a single request - including a streaming gRPC connection - at
> 60 minutes. When the broker stream is closed by the platform, each node
> automatically reconnects with exponential backoff, so this is transparent.
> gRPC keepalive pings are enabled on both sides to keep otherwise-idle streams
> alive within that window.

## Roster and reconnection

The broker pushes the roster on three triggers: when a node connects or
disconnects, the full roster to a node as its first frame on join, and a
periodic rebroadcast (every \~20s) as a safety net for any node that missed an
event-driven update. A node that stops receiving roster heartbeats treats the
broker as down and enters its reconnect loop.

> [!NOTE]
>
> There is a brief window after a node disconnects where nodes can disagree on
> the leader until the updated roster lands everywhere - the same
> eventual-consistency window that gossip has in mesh mode.
