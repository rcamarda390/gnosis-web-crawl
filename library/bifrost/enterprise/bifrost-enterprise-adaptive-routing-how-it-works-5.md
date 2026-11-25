---
title: "How Adaptive Routing Works: Checking a held key again (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works: Checking a held key again (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-6.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works: Checking a held key again (cont. 1).

## Checking a held key again (cont. 1)

```mermaid theme={null}
flowchart TB
    Serving["Serving<br/>in rotation"] -- "provider refuses" --> Held["Held<br/>waiting out the hold"]
    Held -- "wait ends" --> Due["Due<br/>wait is over"]
    Due -- "next request" --> Checking["Checking<br/>one request per node"]
    Checking -- "refused again:<br/>longer wait" --> Held
    Checking -- "5xx or no answer:<br/>same wait" --> Held
    Checking -- "key serves" --> Recovering["Recovering<br/>earns its traffic back,<br/>then full share"]
    Held -. "operator releases it,<br/>or the key is edited" .-> Recovering

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef degraded fill:#FFF8E1,stroke:#F57F17,stroke-width:2px,color:#1A1A1A
    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class Serving healthy
    class Due degraded
    class Recovering recovering
    class Held failing
    class Checking infra
```

## When every key is held

* Key selection skips held keys. When every key of the provider that could serve the request is held, the request is sent anyway rather than refused inside Bifrost, and its answer counts as a check.
* Provider selection leaves out a provider held on every key. When one of its keys is due, one request is sent to that provider first, with the healthy providers as its fallbacks, so a key that is still refused costs one attempt and the request is served by a fallback.
* A request that names a provider held on every key is used as the check only when Redirect Away from Failing Providers is on.

```mermaid theme={null}
flowchart TB
    subgraph Check["The one checking request"]
        direction LR
        R1(["Request<br/>gpt-4o"]) -- "tried first" --> Az1["Azure<br/>every key held, one due"]
        Az1 -- "still refused" --> Oa1["OpenAI<br/>fallback, healthy"]
        Oa1 --> S1(["Served"])
        Az1 -. "serves: released" .-> S1
    end

    subgraph Other["Every other request"]
        direction LR
        R2(["Request<br/>gpt-4o"]) -- "Azure left out" --> Oa2["OpenAI<br/>best healthy provider"]
        Oa2 --> S2(["Served"])
    end

    Check ~~~ Other

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class Oa1,Oa2 healthy
    class Az1 failing
    class R1,R2,S1,S2 infra
    style Check fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
    style Other fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
```

A held key does not return to Recovering on the short timer that brings back other failed keys. It stays out until a check, an operator or a key change releases it.
