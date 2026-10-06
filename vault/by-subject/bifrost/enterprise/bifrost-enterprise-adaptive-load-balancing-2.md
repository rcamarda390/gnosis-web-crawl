---
title: "Adaptive Load Balancing: How Weight Calculation Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-load-balancing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adaptive Load Balancing: How Weight Calculation Works."
relates_to: ["bifrost-enterprise-adaptive-load-balancing", "bifrost-enterprise-adaptive-load-balancing-3"]
---

# Adaptive Load Balancing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-load-balancing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adaptive Load Balancing: How Weight Calculation Works.

## How Weight Calculation Works

Every 5 seconds, the system recalculates a weight for each route from its recent
performance. Three signals drive the score, in priority order:

| Factor | Role | Purpose |
| - | - | - |
| **Error Penalty** | Primary | Penalizes routes with high error rates |
| **Latency Score** | Secondary | Penalizes routes that are slow relative to their peers and to their own baseline |
| **Utilization** | Tuning | Discourages overloading any single high-performing route |

Which signals apply depends on the route's health: healthy routes are scored mainly
on errors and latency, while routes that are actively recovering are scored on latency
and recovery progress so they aren't held back by stale error history. The combined
score maps to a weight on a fixed scale - lower penalties mean higher weight, which
means more traffic - with a floor so no route is ever fully starved while it has a
chance to recover.

```mermaid theme={null}
flowchart LR
    subgraph Inputs["Raw Metrics"]
        E["Error Rate"]
        L["Latency"]
        U["Utilization"]
    end

    subgraph Scoring["Health-aware Scoring"]
        EP["Error Penalty<br/>primary"]
        LP["Latency Score<br/>peer + baseline"]
        US["Utilization<br/>balancing"]
    end

    subgraph Output["Final Weight"]
        NS["Combined Score"]
        FW["Route Weight"]
    end

    E --> EP
    L --> LP
    U --> US
    EP & LP & US --> NS
    NS --> FW
```

***

## Key Capabilities

1. **Automatic Route Health Management**: Routes automatically transition between 4 states (Healthy, Degraded, Failed, Recovering) based on error rates and latency. No manual intervention required when a route fails or recovers.

2. **Fair Traffic Distribution**: The system prevents any single route from being overloaded while still favoring better performers. Low-weight routes always get minimum traffic to prove recovery.

3. **Real-time Dashboard**: Provides visibility into weight distribution, performance metrics (error rates, latency), state transitions, and actual vs expected traffic per route.

<Frame>
  <img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-load-balancing-metrics.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=ecafd7eb4dea6c70d91666d55998baf7" alt="Adaptive Load Balancing Dashboard" width="3492" height="2366" data-path="media/ui-load-balancing-metrics.png" />
</Frame>

4. **Multi-Factor Scoring**: Routes are scored from error rate (the primary, time-decayed signal), a token-aware latency score (comparing a route both to its peers and to its own recent baseline), and fair-share utilization. Recovering routes are scored to favor quick, safe recovery.

5. **Smart Key Selection**: Traffic is distributed probabilistically - higher-weight keys get proportionally more requests, but lower-weight keys keep a small share so potentially-recovered routes are continually re-probed instead of always picking the single best route.

6. **Performance Thresholds**: Pre-tuned error-rate and latency triggers drive state transitions - a route is marked Degraded at the first signs of trouble, Failed on sustained errors or a rate-limit hit, and promoted back to Healthy only after it has proven itself on live traffic.

<Tip>
  The system is designed to be self-healing: it penalizes failing routes quickly, but also decays those penalties rapidly once issues are fixed, so a recovered route returns to full traffic within seconds.
</Tip>

***
