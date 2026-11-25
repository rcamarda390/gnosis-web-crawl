---
title: "Adaptive Routing"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adaptive Routing."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-2.md
---

# Adaptive Routing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adaptive Routing.

> Route every request to the healthiest provider and key, hold back keys a provider refuses, and see what adaptive routing did and why.

Adaptive Routing picks where each request goes from what Bifrost Enterprise observes on live traffic. It makes two choices for every request: the provider that serves the model, and the API key within that provider. A provider or key that starts failing loses its traffic, and gets it back as it recovers, without anyone editing weights or fallbacks.

## Adaptive Routing (continued 1)

```mermaid theme={null}
flowchart LR
    Req(["Requests for<br/>claude-sonnet-4-5"])

    subgraph Regions["Region"]
        direction TB
        US["Node in us-east-1"]
        EU["Node in eu-west-1<br/>ranks on its own traffic"]
    end

    subgraph Providers["Provider, ranked on the us-east-1 node"]
        direction TB
        Bedrock["AWS Bedrock<br/>most traffic"]
        Vertex["Vertex AI<br/>some traffic"]
        Anthropic["Anthropic<br/>failing, left out"]
    end

    subgraph Keys["Key on AWS Bedrock"]
        direction TB
        K1["Key 1<br/>healthy, full share"]
        K2["Key 2<br/>recovering"]
        K3["Key 3<br/>held on every node:<br/>provider refused it"]
    end

    Hist[("Every node records<br/>history for the dashboard,<br/>incidents and request logs")]

    Req --> US
    Req --> EU
    US ==> Bedrock
    US --> Vertex
    US -.-> Anthropic
    Bedrock ==> K1
    Bedrock --> K2
    Bedrock -.-x K3
    Keys -.-> Hist

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class Bedrock,Vertex,K1 healthy
    class K2 recovering
    class Anthropic,K3 failing
    class US,EU,Req,Hist infra
    style Regions fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
    style Providers fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
    style Keys fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
```

## What it does

| Capability | What you get |
| - | - |
| Provider selection | For a request that does not name a provider, the healthiest provider for the model is picked and the other healthy ones become its fallbacks. |
| Key selection | Within the chosen provider, the key is picked by live health, latency and load instead of only the weights you set. |
| Held keys | A key the provider refuses (rejected credential, exhausted quota, no model access, retired model, blocked region, rate limit) is taken out of rotation on every node and checked again by a single live request after a wait. When every key is held, the request is sent anyway and its answer counts as the check; see [When every key is held](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md). |
| Redirecting named providers | Optional. A request that names a provider that is failing for its model can be sent to a healthy provider, or to its own fallbacks. |
| Routing history and incidents | Every node records key and provider health and every decision it changes, so the dashboard can show what happened, when, and what adaptive routing did about it. |

> [!NOTE]
>
> Adaptive routing never sends requests of its own to a provider: no health checks, pings or test calls. Everything it knows comes from your live traffic and from how the routing decisions it made turned out. Even a held key is checked by letting one of your real requests through to it.

Each node reads health from its own traffic, so nothing waits on another node to decide. The exception is a held key: a provider refuses a key the same way from everywhere, so a hold is shared with every node.
