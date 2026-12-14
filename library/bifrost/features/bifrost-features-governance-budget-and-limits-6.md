---
title: "Budget and Limits: Examples"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Examples."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-5.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-7.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Examples.

## Examples

Scope a chat request to a customer by ID:

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: <your-virtual-key>" \
  -H "x-bf-customer-id: cust_acme" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

Or scope by name instead:

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: <your-virtual-key>" \
  -H "x-bf-customer-name: Acme Corp" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

## Validation

The customer scope is validated before the request reaches a provider, and it fails closed: an invalid scope is rejected even when budget and rate-limit enforcement is otherwise skipped. A request is rejected with 400 Bad Request when the scope header is:

* present but empty or whitespace-only,
* an ID or name that does not match any customer, or
* a customer that exists but is not attached to the virtual key's team.

Example error response:

```json theme={null}
{
  "error": {
    "message": "customer \"Acme Corp\" is not attached to this team"
  }
}
```

## Configuration Guide

Configure provider-level budgets and rate limits using any of these methods:

> [tab] Web UI
>
> The Bifrost Web UI provides an intuitive interface for configuring provider-level governance through the Virtual Keys management page.
>
> ### Creating Virtual Keys with Provider Configs
>
> 1. Navigate to Virtual Keys: Go to Virtual Keys page in the Bifrost dashboard
> 2. Create New Virtual Key: Click "Create Virtual Key" button
> 3. Configure Providers: In the "Provider Configurations" section:
>    * Add multiple providers with individual weights
>    * Set provider-specific budgets and rate limits
>    * Configure allowed models per provider
>
> ### Provider Configuration Interface
>
> Virtual Key Provider Configuration Interface
>
> Key Features:
>
> * Visual Provider Cards: Each provider displays as an expandable card
> * Budget Controls: Set spending limits with reset periods per provider
> * Rate Limit Controls: Configure token and request limits independently
> * Model Filtering: Specify allowed models for each provider
> * Weight Distribution: Visual indicators for load balancing weights
> * Real-time Validation: Immediate feedback on configuration errors
>
> ### Monitoring Provider Usage
>
> Provider Usage Sheet
>
> The info sheet for the virtual key provides real-time monitoring of:
>
> * Budget consumption per provider
> * Rate limit utilization (tokens and requests)
> * Provider availability status
> * Usage trends and forecasting
