---
title: "Budget and Limits"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-2.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits.

> Enterprise-grade budget management and cost control with hierarchical budget allocation through virtual keys, teams, and customers.

## Overview

> [!WARNING]
>
> Running multiple OSS Bifrost nodes with a Postgres backend is not supported.
>
> Here is the short technical explanation:
>
> * Bifrost is designed to keep all critical information in memory, including provider configs, API keys, budgets, usage, and traffic distribution.
> * Once a node is initialized, it does not read this information back from the database.
> * In the Enterprise version, we use a slightly modified version of RAFT to synchronize this state in real time across nodes, while the database acts only as a dumb store.
> * Based on our current view, OSS is sufficient for startups and medium-scale teams, and can easily handle around 3,000–5,000 RPS on a single instance.
> * If you need high availability and enterprise capabilities such as real-time synchronization, the Enterprise plan is the right fit.
> * And yes, that is part of how we draw the OSS vs Enterprise line 💰.

Budgeting and rate limiting are a core feature of Bifrost's governance system managed through [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md).

Bifrost's budget management system provides comprehensive cost control and financial governance for enterprise AI deployments. It operates through a hierarchical budget structure that enables granular cost management, usage tracking, and financial oversight across your entire organization.

Core Hierarchy:

```
Customer (has independent budget)
    ↓ (one-to-many)
Team (has independent budget)
    ↓ (one-to-many)
Virtual Key (has independent budget + rate limits)
    ↓ (one-to-many)
Provider Config (has independent budget + rate limits)

OR

Customer (has independent budget)
    ↓ (direct attachment)
Virtual Key (has independent budget + rate limits)
    ↓ (one-to-many)
Provider Config (has independent budget + rate limits)

OR

Virtual Key (standalone - has independent budget + rate limits)
    ↓ (one-to-many)
Provider Config (has independent budget + rate limits)
```

Key Capabilities:

## Overview (cont. 1)

* Virtual Keys - Primary access control via x-bf-vk header (exclusive team OR customer attachment)
* Budget Management - Independent budget limits at each hierarchy level with cumulative checking
* Rate Limiting - Request and token-based throttling at the provider config, virtual key, team, and customer levels
* Provider-Level Governance - Granular budgets and rate limits per AI provider within a virtual key
* Model/Provider Filtering - Granular access control per virtual key
* Usage Tracking - Real-time monitoring and audit trails
* Audit Headers - Optional team and customer identification

## Cost Calculation

Bifrost automatically calculates costs based on:

* Provider Pricing - Real-time model pricing data
* Token Usage - Input + output tokens from API responses
* Request Type - Different pricing for chat, text, embedding, speech, transcription
* Cache Status - Reduced costs for cached responses
* Batch Operations - Volume discounts for batch requests

All cost calculation details are covered in [Architecture > Framework > Model Catalog](by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog.md).
