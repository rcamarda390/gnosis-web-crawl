---
title: "How Adaptive Routing Works: What holds a key (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works: What holds a key (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-5.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works: What holds a key (cont. 1).

## What holds a key (cont. 1)

```mermaid theme={null}
flowchart LR
    subgraph Rejected["Key rejected (401): holds the whole key"]
        direction TB
        KA["Key A<br/>OpenAI"]
        A1["gpt-4o: held"]
        A2["gpt-4o-mini: held"]
        A3["o3: held"]
    end

    subgraph NoAccess["No model access (404): holds one model"]
        direction TB
        KB["Key B<br/>Azure"]
        B1["gpt-4o: held"]
        B2["gpt-4o-mini: serving"]
        B3["o3: serving"]
    end

    KA --- A1
    KA --- A2
    KA --- A3
    KB --- B1
    KB --- B2
    KB --- B3
    Rejected ~~~ NoAccess

    classDef healthy fill:#E8F5E9,stroke:#1B5E20,stroke-width:2px,color:#1A1A1A
    classDef failing fill:#FFEBEE,stroke:#B71C1C,stroke-width:2px,color:#1A1A1A
    classDef infra fill:#F5F5F5,stroke:#616161,stroke-width:2px,color:#1A1A1A
    class B2,B3 healthy
    class KA,A1,A2,A3,B1 failing
    class KB infra
    style Rejected fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
    style NoAccess fill:transparent,stroke:#9E9E9E,stroke-dasharray:4 4
```

## How long a key is held

* When the provider says how long to wait, that wait is used, whatever the reason. It is read from the same headers and error details as [provider retry hints](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#provider-retry-hints), and is never shorter than 10 seconds.
* Otherwise the wait climbs a ladder. It starts at 30 seconds and doubles after each failed check, up to the cap for the reason in the table above.
* A wait from the ladder varies by 10 percent either way, so the nodes of a cluster do not all check the same key in the same second. A wait the provider stated is used as given.
* Refusals from requests that were already in flight when the key was held do not lengthen the wait. Only a failed check moves the key up the ladder.
* A key that is held again for the same reason within 10 minutes of being released resumes the rung it was on, so a key that keeps flapping does not restart at 30 seconds. After an operator releases it or the key is edited, the ladder starts again at 30 seconds.

The wait doubles from 30 seconds after each failed check up to the cap for its reason, while a provider-stated wait is used as given with a 10 second floor

## Checking a held key again

When the wait is over, the key is due. The next request that could use the key is let through to it, one request per node. Every other request keeps skipping the key until the answer comes back.

| The check's answer | What happens |
| - | - |
| The key serves | The hold is released and the key goes to Recovering, so it earns its traffic back instead of returning at full share. |
| The same refusal | The key is held again on the next rung of the ladder, or for the provider's new wait. |
| An answer that shows the refusal no longer applies, such as a 429 from a key held for a rejected credential | The hold is released. The new answer is recorded on its own if it is itself a refusal. |
| A network error or a 5xx | The key is held again on the same rung. The answer says nothing about the key. |

A check that never reports back, such as a cancelled request, frees the slot after 5 minutes. A refusal on a request that named the key after its wait ran out holds the key again and doubles the wait, like a failed check. The incident shows these as Refused again.
