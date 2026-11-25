---
title: "How Adaptive Routing Works: Releasing held keys"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works: Releasing held keys."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-5.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works: Releasing held keys.

## Releasing held keys

Besides a check that succeeds, a hold is released when:

* An operator releases it, from the dashboard or the API. The key goes to Recovering, and starts again at the bottom of the ladder if the provider refuses it again.
* The key is edited, or the vault rotates it. Every hold on the key is released on every node, for every model, since the provider's answers applied to the key as it was.
* The key or its provider is deleted. Its holds and its health are removed on every node.

On the [dashboard](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md), a provider row with held keys shows N keys held, and each held key row shows a Held chip with the time to its next check. Click either to open Held keys, which lists every hold with the provider's reason and its own words, when it started, and the next check. Release returns one key, or one model of a key; Release all returns every held key.

Releasing needs AdaptiveRouter: Update (see [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md)). Through the API:

```bash theme={null}
# Release every model of one key
curl -X POST http://localhost:8080/api/adaptive-routing/conditions/clear \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"provider": "openai", "key_id": "key-uuid"}'
```

Name a model as well to release one model of the key, or send no body to release every held key. A hold on the whole key, such as a rejected credential, is released only by naming the key without a model. The release reaches every node.

## Across the cluster

```mermaid theme={null}
flowchart LR
    N1["Node 1, us-east<br/>sees the provider<br/>refuse a key"]
    N4["Node 4, eu-west, joining<br/>starts with the<br/>leader's held keys"]
    N2["Node 2, us-east<br/>cluster leader, holds it too"]
    N3["Node 3, eu-west<br/>holds it too"]
    Store[("Config store<br/>restores held keys to<br/>a node that starts alone")]

    N1 -- held --> N2
    N1 -- "held on every node,<br/>in every region" --> N3
    N4 -- "on joining, asks the<br/>leader for its held keys" --> N2
    N2 -- "writes the held keys every<br/>Save Routing State interval" --> Store

    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class N4 recovering
    class N1 failing
    class N2,N3,Store infra
```

* Every node holds a key another node saw refused, in every region, before it sends that key a request of its own. A provider almost always refuses a key the same way from every region, so unlike health, holds are not kept per node.
* Each node lets its own one request through when a key is due. A failed check on one node moves the key up the ladder on every node, and a release on any node releases it everywhere.
* A node that joins a running cluster asks the cluster leader for its held keys as it joins, and retries until the leader answers, so it does not have to find each refused key again.
* Holds survive restarts. The cluster leader writes the held keys to the config store every Save Routing State Every interval (5 minutes by default), and a node that starts while no other node is running restores them.

## In the request logs

Every hold, check and release is written to the request's routing logs, so a request that skipped a key says why:

Routing engine logs in a request's log detail showing a held key being skipped and then checked

When the provider named a wait shorter than 10 seconds, the first line says so: It asked for 1s; holding that key back for 10s, which is the shortest hold the load balancer applies.
