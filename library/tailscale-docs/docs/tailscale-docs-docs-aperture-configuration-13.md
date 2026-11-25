---
title: "Aperture configuration reference: quotas"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: quotas."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-12.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-14.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: quotas.

## quotas

The quotas section specifies dollar-based spending limits using token buckets. Each bucket has a capacity (maximum balance) and a refill rate. When a request's estimated cost would bring a bucket below zero, Aperture rejects the request with HTTP 429.

For step-by-step instructions, refer to [set per-user spending limits][docs-aperture-set-per-user-spending-limits] and [set a team-wide budget][docs-aperture-set-team-budget]. To check and refill budgets, refer to [check and refill budgets][docs-aperture-monitor-quota-balances].

```json
"quotas": {
  // Per-user daily budget: refills $5/day, can burst up to $10
  "daily:<user>": {
    "capacity": "$10.00",
    "rate": "$5.00/day",
    "on_exceed": "reject",
  },

  // Shared pool across all users who reference it
  "eng-team-pool": {
    "capacity": "$100.00",
    "rate": "$100.00/day",
    "on_exceed": "reject",
  },

  // Per-user limit for expensive models
  "opus:<user>": {
    "capacity": "$5.00",
    "rate": "$2.50/day",
    "on_exceed": "reject",
  },
}
```

Each quota accepts the following fields:

| Field       | Format               | Description                                                                                                 |
| :---------- | :------------------- | :---------------------------------------------------------------------------------------------------------- |
| capacity  | "$<amount>"        | Maximum balance the bucket can hold (must be greater than zero). Also the starting balance for new buckets. |
| rate      | "$<amount>/<unit>" | How fast the bucket refills. Units: min, hour, day, week, month (30 days).                        |
| on_exceed | "reject"           | Action when a request would bring the bucket below zero. The supported value is "reject" (HTTP 429).      |

Quota configuration uses dollar strings (for example, "$10.00"). [Hook payloads][ar-hooks] represent the same values in nanodollars (1 dollar = 1,000,000,000 nanodollars).

#### Template variables

## quotas (cont. 1)

Quota names can include template variables that expand at request time:

| Template | Expands to                                                                                  | Example                                             |
| :------- | :------------------------------------------------------------------------------------------ | :-------------------------------------------------- |
| <user> | Caller's Tailscale login name or tag combination                                            | daily:<user> expands to daily:alice@example.com |
| <node> | Caller's node ID (a distinct quota for each node, even if nodes share the same user or tag) | device:<node> expands to device:n8f3a2c9d1CNTRL |

Quotas without a template variable (for example, eng-team-pool) create a single shared bucket.

#### Attach quotas to grants

A quota defined in quotas takes effect only when a grant references it. When a request matches a grant, Aperture charges all quotas listed in that grant at the same time:

```json
"grants": [
  {
    "src": ["*"],
    "app": {
      "tailscale.com/cap/aperture": [
        {
          "models": "**",
          "quotas": [
            {"bucket": "daily:<user>"},
            {"bucket": "eng-team-pool"},
          ],
        },
      ],
    },
  },
]
```

#### How multiple quotas interact

When a grant references multiple quota buckets, all buckets must have a positive balance for the request to proceed. If any single bucket is exhausted, Aperture rejects the request, even if other buckets have remaining balance.

After the response completes, Aperture deducts the estimated cost from every referenced bucket at the same time.

A request can match multiple grants, each with their own quotas. Aperture collects and enforces all matching quotas together.

To charge buckets sequentially instead of in parallel, use overdrafts.

#### Overdrafts
