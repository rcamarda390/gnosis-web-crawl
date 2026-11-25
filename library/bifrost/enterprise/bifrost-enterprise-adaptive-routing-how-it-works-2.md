---
title: "How Adaptive Routing Works: Keys"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works: Keys."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-3.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works: Keys.

## Keys

A key has a state for each model it serves.

| State | What it means | Traffic |
| - | - | - |
| Healthy | Serving normally. | Its full share. |
| Degraded | A small share of its requests fail, or it is much slower than usual. | Less than its share. |
| Failed | Failing steadily, or held because the provider refused it. | None, apart from the single request that checks a held key. |
| Recovering | Back after a failure or a hold. | A reduced share that grows as it serves cleanly, until it is Healthy again. |

A sharp burst of errors moves a key straight to Failed without passing through Degraded. A Failed key that is not held returns to Recovering on its own after a short wait.

## Providers

A provider has a state for each model, rolled up from the keys that can serve that model.

| State | When |
| - | - |
| Healthy | Every key is serving. |
| Degraded | Some keys failed and the rest still serve. The provider stays in rotation and in fallback chains. |
| Failed | Every key that can serve the model failed. The provider is left out until a key recovers. |

A key that has never been sent a request keeps the provider out of Failed, because it is the key selection would try next. Keys that cannot serve the model, such as a disabled key or a key restricted to other models, do not count.

## What counts against a key

| The request ended with | Counted as a failure of the key? |
| - | - |
| A provider error, a rate limit or an error from a refused key | Yes |
| A timeout | Yes |
| An error caused by the request itself, such as an invalid parameter or a context that is too long | No. No key would have served it. |
| The caller cancelling the request | No |
| A key the caller sent in the request (x-bf-direct-key) | No. Adaptive routing only measures keys it can pick. |

Failures are classified as described in [Retries and Fallbacks](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#how-failures-are-classified). A key that was tried and rotated away from within the same request counts as a failure of that key.

## Requests that name a provider

A request names its provider when the caller sends provider/model, or when a routing rule or the virtual key set the provider. By default adaptive routing leaves such a request as it is, apart from picking the key. [The settings](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md) decide when it may add fallbacks or move the request; this section covers what happens when it does.

```mermaid theme={null}
flowchart TB
    Req(["Request names a provider"]) --> Failing{{"Is that provider failing<br/>for the model?"}}
    Failing -- no --> Sent["Sent to the named provider"]
    Failing -- yes --> Redirect{{"Is Redirect Away from<br/>Failing Providers on?"}}
    Redirect -- no --> Kept["Kept on the failing provider"]
    Redirect -- "yes, Redirect To is<br/>Best healthy provider" --> Best["Moved to a healthy<br/>provider for the model"]
    Redirect -- "yes, Redirect To is<br/>The request's own fallbacks" --> Own["Moved to its first fallback<br/>that is not failing"]
    Best --> Last["The failing provider stays<br/>as the last fallback"]
    Own --> Last

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef recovering fill:#E3F2FD,stroke:#0D47A1,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class Sent healthy
    class Best,Own recovering
    class Kept failing
    class Req,Failing,Redirect,Last infra
```

With Add Fallbacks When a Provider Is Named on, the request keeps its provider, its own fallbacks come first, and the healthy providers for the model follow. The model name is also mapped to each provider's own name for it.

With Redirect Away from Failing Providers on, a request whose named provider is failing for its model is moved:
