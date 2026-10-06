---
title: "Clustering: Running the broker"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Running the broker."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-4", "bifrost-enterprise-clustering-6"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Running the broker.

## Running the broker

The broker is **not** a separate binary - the same Bifrost Enterprise image
runs as the broker when started with the `-mode=broker` flag (or the
`BIFROST_MODE=broker` environment variable):

```bash theme={null}
bifrost-enterprise -mode=broker -app-dir /app/data
```

In broker mode the process branches before the normal server bootstrap: it starts
**only** the relay gRPC server and runs no database, providers, plugins, or
HTTP gateway. It reads `cluster_config.broker` from the same `config.json` and
serves on `broker.listen_port` (default `50051`). A standard gRPC health
service is registered for readiness probes.

## Deploying on Cloud Run

<Warning>
  All nodes must connect to the **same** broker process. Fan-out cannot span
  multiple broker instances, so the broker must run as a **single instance**.
</Warning>

**Broker service:**

* Deploy as a Cloud Run service with `min-instances=1` and `max-instances=1`.
* Enable **HTTP/2** (end-to-end) so gRPC works.
* Expose on `:443`; nodes use the service URL as `broker.address` with `tls: true`.
* Set the Cloud Run container port to `50051` so it matches
  `cluster_config.broker.listen_port`, or override `listen_port` to `8080` to
  match Cloud Run's default `$PORT`.
* Set `auth_token` so only your nodes can connect.

**Node services:**

* Deploy normally - they only need outbound access to the broker URL.
* Set `cluster_config.type` to `broker` and `broker.address` to the broker URL.

<Note>
  Cloud Run caps a single request - including a streaming gRPC connection - at
  60 minutes. When the broker stream is closed by the platform, each node
  automatically reconnects with exponential backoff, so this is transparent.
  gRPC keepalive pings are enabled on both sides to keep otherwise-idle streams
  alive within that window.
</Note>

## Roster and reconnection

The broker pushes the roster on three triggers: when a node connects or
disconnects, the full roster to a node as its first frame on join, and a
periodic rebroadcast (every \~20s) as a safety net for any node that missed an
event-driven update. A node that stops receiving roster heartbeats treats the
broker as down and enters its reconnect loop.

<Note>
  There is a brief window after a node disconnects where nodes can disagree on
  the leader until the updated roster lands everywhere - the same
  eventual-consistency window that gossip has in mesh mode.
</Note>

***

## Service Discovery Methods

Bifrost supports 6 service discovery methods to fit any infrastructure. Choose based on your deployment environment:

<CardGroup cols={2}>
  <Card title="Kubernetes" icon="dharmachakra" href="#kubernetes-discovery">
    Native K8s pod discovery via label selectors
  </Card>

  <Card title="Consul" icon="diamond" href="#consul-discovery">
    HashiCorp Consul service mesh integration
  </Card>

  <Card title="etcd" icon="database" href="#etcd-discovery">
    etcd-based distributed discovery
  </Card>

  <Card title="DNS" icon="globe" href="#dns-discovery">
    Traditional DNS SRV record discovery
  </Card>

  <Card title="UDP Broadcast" icon="tower-broadcast" href="#udp-broadcast-discovery">
    Local network broadcast discovery
  </Card>

  <Card title="mDNS" icon="wifi" href="#mdns-discovery">
    Multicast DNS for local development
  </Card>
</CardGroup>

***

## Kubernetes Discovery

**Best for:** Kubernetes deployments with StatefulSets or Deployments

Kubernetes discovery uses the K8s API to automatically discover pods based on label selectors. This is the most common method for cloud-native deployments.

## How It Works

1. Each Bifrost pod queries the Kubernetes API for pods matching the label selector
2. Discovers pod IPs automatically as pods scale up/down
3. Works seamlessly with StatefulSets, Deployments, and DaemonSets
4. No external dependencies required
