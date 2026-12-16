---
title: "Adaptive Routing: Limits"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adaptive Routing: Limits."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-4.md
---

# Adaptive Routing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adaptive Routing: Limits.

## Limits

* Health is per node. Each node scores providers and keys from its own traffic, so two nodes can briefly disagree, and nodes in different regions see their own latency. Held keys are shared across the cluster.
* Changes follow traffic. Health is recalculated every few seconds, so a provider that starts failing loses traffic within seconds, not on the first error. Retries and fallbacks protect each request in the meantime.
* New keys start at full share. A key or provider adaptive routing has not measured yet competes at a fair share and settles within a cycle or two.
* Ranking is relative. Providers and keys are ranked against each other, not against a fixed latency or cost target. Cost and budget decisions belong to [governance](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md).
