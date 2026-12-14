---
title: "Budget and Limits: Budget Checking Flow"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Budget Checking Flow."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-3.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Budget Checking Flow.

## Budget Checking Flow

When a request is made with a virtual key, Bifrost checks all applicable budgets independently in the hierarchy. Each budget must have sufficient remaining balance for the request to proceed.

Checking Sequence:

For VK → Team → Customer:

```
1. ✓ Provider Config Budget (if provider config has budget)
2. ✓ VK Budget (if VK has budget)
3. ✓ Team Budget (if VK's team has budget)
4. ✓ Customer Budget (if team's customer has budget)
```

For VK → Customer (direct):

```
1. ✓ Provider Config Budget (if provider config has budget)
2. ✓ VK Budget (if VK has budget)
3. ✓ Customer Budget (if VK's customer has budget)
```

For Standalone VK:

```
1. ✓ Provider Config Budget (if provider config has budget)
2. ✓ VK Budget (if VK has budget)
```

Important Notes:

* All applicable budgets must pass - any single budget failure blocks the request
* Budgets are independent - each tracks its own usage and limits
* Costs are deducted from all applicable budgets - same cost applied to each level
* Rate limits checked at every level that has one - provider config, virtual key, team, and customer
* Provider selection - providers that exceed their budget or rate limits are excluded from [routing](by-subject/bifrost/features/bifrost-features-governance-routing.md)

Example:

```
- Provider config budget: $4/$5 remaining ✓
- VK budget: $9/$10 remaining ✓
- Team budget: $15/$20 remaining ✓
- Customer budget: $45/$50 remaining ✓
- Result: Allowed (no budget is exceeded)

- After request:
    - Request cost: $2
    - Updated Provider=$6/$5, VK=$11/$10, Team=$17/$20, Customer=$47/$50
    - Then the next request will be blocked (both provider and VK budgets exceeded).
```

## Rate Limiting

Rate limits protect your system from abuse and manage traffic by setting thresholds on request frequency and token usage over a specific time window. Rate limits can be configured at the Provider Config, Virtual Key, Team, and Customer levels. A team or customer has at most one rate limit of its own.

Bifrost supports two types of rate limits that work in parallel:

* Request Limits: Control the maximum number of API calls that can be made within a set duration (e.g., 100 requests per minute).
* Token Limits: Control the maximum number of tokens (prompt + completion) that can be processed within a set duration (e.g., 50,000 tokens per hour).

### Rate Limit Hierarchy

Rate limits are checked in hierarchical order:

```
1. ✓ Provider Config Rate Limits (if provider config has rate limits)
2. ✓ Virtual Key Rate Limits (if VK has rate limits)
3. ✓ Team Rate Limit (if the VK's team has one)
4. ✓ Customer Rate Limit (if the customer has one)
```

For a request to be allowed, it must pass both the request limit and token limit checks at all applicable levels. If a provider config exceeds its rate limits, that provider is excluded from routing, but other providers within the same virtual key remain available.

### Provider-Level Rate Limiting

Provider configs within a virtual key can have independent rate limits, enabling:

* Per-Provider Throttling: Different rate limits for OpenAI vs Anthropic
* Provider Isolation: Rate limit violations on one provider don't affect others
* Granular Control: Fine-tune limits based on provider capabilities and costs

## Reset Durations

Budgets and rate limits support flexible reset durations:

Format Examples:

* 1m - 1 minute
* 5m - 5 minutes
* 1h - 1 hour
* 1d - 1 day
* 1w - 1 week
* 1M - 1 month
* 1Q - 1 quarter (budgets only)
* 1Y - 1 year

Common Patterns:

* Rate Limits: 1m, 1h, 1d for request throttling
* Budgets: 1d, 1w, 1M, 1Q, 1Y for cost control

> [!NOTE]
>
> 1Q is available on budgets only. Rate limits carry no quarter definition, so a quarterly token or request limit is not offered.
