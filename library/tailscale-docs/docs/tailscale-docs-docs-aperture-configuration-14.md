---
title: "Aperture configuration reference: quotas (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: quotas (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-13.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-15.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: quotas (cont. 2).

## quotas (cont. 2)

Overdrafts chain quota buckets so a request falls back to additional buckets when the primary bucket is exhausted. Add an overdrafts list to a quota entry in a grant. The list names the buckets to borrow from, in order. Overdrafts live on the grant assignment, not on the bucket definition, so the same bucket can be a primary quota for some users and an overflow target for others.

```json
"grants": [
  {
    "src": ["group:eng"],
    "app": {
      "tailscale.com/cap/aperture": [
        {
          "models": "**",
          "quotas": [
            {"bucket": "daily:<user>", "overdrafts": ["eng-team-pool"]},
          ],
        },
      ],
    },
  },
]
```

A request draws from the primary bucket first, then from each overflow bucket in order. A single request can split across buckets: if the primary bucket has $0.50 left and the request costs $2.00, Aperture takes $0.50 from the primary bucket and $1.50 from the next bucket. The last bucket in a chain can go negative to cover a request. While the combined balance of the chain is at or below zero, Aperture rejects requests until a refill restores it. Aperture rejects a request only after the whole chain cannot cover its cost.

An overflow target that references an undefined bucket is skipped and never makes the primary stricter.

When separate grants contribute overdrafts for the same primary bucket, Aperture merges them into one deterministic order, preserving the order within each grant. This merged order is hard to predict, so keep overdrafts that must run in a specific order within a single grant. If those grants disagree about the order, so that one grant lists a bucket before another while a second grant lists them in the opposite order, Aperture rejects the configuration when you save it and returns HTTP 400.

## quotas (cont. 3)

Buckets that are referenced only as overflow targets are classified as overdraft-only and appear in a separate section of the quota usage views. For step-by-step setup and troubleshooting, refer to [Configure overdraft quotas][docs-aperture-configure-overdrafts].

#### Bucket lifecycle

Aperture persists quota bucket balances. When you update a quota definition (for example, changing the capacity or refill rate), Aperture adjusts existing balances to match the new settings and caps each balance at the new capacity. Aperture removes buckets whose quota definitions you delete from the configuration.

> Note:
>
> If you reduce a bucket's capacity, Aperture caps any existing balance above the new capacity to the new value. You cannot recover the excess.

#### Quota examples

The following examples show common quota configurations.

##### Per-user quota

Each user gets their own bucket with independent capacity and refill rate:

```json
"quotas": {
  "daily:<user>": {
    "capacity": "$10.00",
    "rate": "$5.00/day",
    "on_exceed": "reject",
  },
},
"grants": [
  {
    "src": ["*"],
    "app": {
      "tailscale.com/cap/aperture": [
        { "role": "user" },
        { "models": "**",
          "quotas": [{"bucket": "daily:<user>"}] },
      ],
    },
  },
]
```

This creates a separate bucket for each user (for example, daily:alice@example.com, daily:bob@example.com), each with $10 capacity and a $5/day refill.

##### Quota scoped to specific models

Apply a quota only when the request targets specific models:

```json
"quotas": {
  "opus:<user>": {
    "capacity": "$5.00",
    "rate": "$2.50/day",
    "on_exceed": "reject",
  },
},
"grants": [
  {
    "src": ["*"],
    "app": {
      "tailscale.com/cap/aperture": [
        // General access, no quota
        { "models": "**" },
        // Additional quota for Opus models only
        {
          "models": "*/claude-opus*",
          "quotas": [{"bucket": "opus:<user>"}],
        },
      ],
    },
  },
]
```
