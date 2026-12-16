---
title: "How Adaptive Routing Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-2.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works.

> How adaptive routing picks providers and keys, the states they move through, what it does with requests that name a provider, and how it holds and releases keys a provider refuses.

## Two choices per request

Every request goes through two choices.

1. Provider. For a request that does not name a provider, adaptive routing picks the healthiest provider that serves the model. The other healthy providers become its fallbacks, best first. Providers that [governance](by-subject/bifrost/features/bifrost-features-governance-routing.md) does not allow for the request are never considered.
2. Key. On the provider the request goes to, adaptive routing picks the key. Healthier, faster and less loaded keys get more of the traffic, but every usable key keeps a share, so a key that has recovered is noticed.

Each node keeps the health of every provider and key from the requests it sends, and recalculates it every few seconds.

## Two choices per request (cont. 1)

```mermaid theme={null}
flowchart LR
    Req(["Request<br/>model: gpt-4o"])

    subgraph Provider["1. Pick a provider"]
        direction LR
        OpenAI["OpenAI<br/>healthy, picked"]
        Azure["Azure<br/>degraded, fallback"]
        Groq["Groq<br/>failed, left out"]
    end

    subgraph Key["2. Pick a key on OpenAI"]
        direction LR
        PK1["prod-key-1<br/>healthy"]
        PK2["prod-key-2<br/>recovering, less traffic"]
        PK3["prod-key-3<br/>held, skipped"]
    end

    Resp(["Provider response"])
    Tracker["Health tracker<br/>errors count most,<br/>then latency and load;<br/>updates both picks"]

    Req --> Provider
    Provider --> Key
    Key --> Resp
    Resp -- recorded --> Tracker

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef degraded fill:#FFF8E1,stroke:#F57F17,stroke-width:2px,color:#1A1A1A
    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class OpenAI,PK1 healthy
    class Azure degraded
    class PK2 recovering
    class Groq,PK3 failing
    class Req,Resp,Tracker infra
    style Provider fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
    style Key fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
```

## How health is judged

Errors count the most, then latency, then load. Latency is judged against the other keys and against the key's own recent latency, so a key that is slow for its model stands out even if every key is slow. The exact weights are internal and change as Bifrost is tuned; the dashboard shows each key's score over time if you want to see how it moved.

## States

```mermaid theme={null}
flowchart TB
    H["Healthy<br/>full share of traffic"]
    D["Degraded<br/>less traffic"]
    F["Failed<br/>kept out of rotation"]
    R["Recovering<br/>earns its traffic back"]

    H -- "errors or slow" --> D
    D -- settles --> H
    D -- "keeps failing" --> F
    H -. "sharp burst of errors,<br/>or held" .-> F
    F -- "wait or hold passes" --> R
    R -- "fails again" --> F
    R -- "earns its share back" --> H

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef degraded fill:#FFF8E1,stroke:#F57F17,stroke-width:2px,color:#1A1A1A
    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    class H healthy
    class D degraded
    class R recovering
    class F failing
```
